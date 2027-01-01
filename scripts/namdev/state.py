#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Atomic state/control-plane helper and validator for Namdev ingestion.

Manages ``scripts/namdev/logs/STATE.json`` and
``scripts/namdev/logs/ANOMALIES.jsonl`` with:

* frozen schema validation (exact keys, types, step progression, gate checks);
* atomic writes (same-directory temp file + ``flush`` + ``os.fsync`` +
  ``os.replace`` with temp-file cleanup on failure);
* strict refusal to advance past a failed gate, skipped step, or active blocker;
* safe anomaly appending (schema check, duplicate-ID guard, atomic write);
* ``--validate`` and ``--summary`` CLI checks.

Usage:
    python3 scripts/namdev/state.py --validate
    python3 scripts/namdev/state.py --summary
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_STATE_PATH = ROOT / "scripts" / "namdev" / "logs" / "STATE.json"
DEFAULT_ANOMALIES_PATH = ROOT / "scripts" / "namdev" / "logs" / "ANOMALIES.jsonl"

SCHEMA_VERSION = 1
PLAN_PATH = "docs/NAMDEV_PLAN.md"

VALID_STATUSES: tuple[str, ...] = ("pending", "in_progress", "blocked", "done")
VALID_DISPOSITIONS: tuple[str, ...] = ("open", "resolved", "accepted", "excluded")
KNOWN_SOURCE_FAMILIES: tuple[str, ...] = (
    "sggs",
    "wikisource_abhangagatha",
    "hindi_padavali",
    "padavali_v4_appendix",
    "cross_source",
    "pipeline",
)

STATE_REQUIRED_KEYS: tuple[str, ...] = (
    "schema_version",
    "plan",
    "current_phase",
    "current_step",
    "status",
    "completed_steps",
    "blocked",
    "last_gate",
    "metrics",
    "next_action",
    "resume_hint",
    "last_updated",
)
BLOCKED_REQUIRED_KEYS: tuple[str, ...] = ("step", "reason", "needed")
LAST_GATE_REQUIRED_KEYS: tuple[str, ...] = ("command", "exit_code", "finished_at")
ANOMALY_REQUIRED_KEYS: tuple[str, ...] = (
    "id",
    "timestamp",
    "phase",
    "step",
    "source_family",
    "source_ref",
    "kind",
    "detail",
    "evidence",
    "disposition",
    "resolution",
    "linked_uid",
)

PHASE_STEPS: dict[str, tuple[str, ...]] = {
    "0": ("0.1", "0.2", "0.3", "0.4"),
    "1": ("1.1", "1.2", "1.3", "1.4", "1.5"),
    "2": ("2.1", "2.2", "2.3", "2.4"),
    "3": ("3.1", "3.2", "3.3", "3.4"),
    "4": ("4.1", "4.2", "4.3", "4.4"),
    "5": ("5.1", "5.2", "5.3", "5.4"),
    "6": ("6.1", "6.2", "6.3", "6.4", "6.5"),
    "7": ("7.1", "7.2", "7.3", "7.4", "7.5"),
    "8": ("8.1", "8.2", "8.3"),
}
ALL_BASE_STEPS: tuple[str, ...] = tuple(
    step for phase in sorted(PHASE_STEPS, key=int) for step in PHASE_STEPS[phase]
)
BASE_STEP_SET: frozenset[str] = frozenset(ALL_BASE_STEPS)
CHECKPOINT_STEPS: frozenset[str] = frozenset(
    {"0.4", "1.5", "2.4", "3.4", "4.4", "5.4", "6.5", "7.5", "8.3"}
)
WAVE_PARENT_STEPS: frozenset[str] = frozenset({"6.3", "6.4"})
WAVE_STEP_RE = re.compile(r"^6\.(3|4)\.([1-9][0-9]*)$")
ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


class StateError(ValueError):
    """Raised when STATE.json, ANOMALIES.jsonl, or a transition is invalid."""


def utc_now_iso() -> str:
    """Return the current UTC timestamp formatted as ``YYYY-MM-DDTHH:MM:SSZ``."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _is_exact_int(value: Any) -> bool:
    return type(value) is int


def _is_nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_valid_iso_utc(value: Any) -> bool:
    if not isinstance(value, str) or not ISO_UTC_RE.match(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return False
    return True


def is_valid_step(step: Any) -> bool:
    """Return True if ``step`` is a canonical plan step or Phase 6 wave step."""
    if not isinstance(step, str):
        return False
    if step in BASE_STEP_SET:
        return True
    return WAVE_STEP_RE.match(step) is not None


def step_phase(step: str) -> str:
    """Return the leading phase number string for a valid step."""
    if not is_valid_step(step):
        raise StateError(f"invalid step identifier: {step!r}")
    return step.split(".", 1)[0]


def step_sort_key(step: str) -> tuple[int, int, int]:
    """Return a deterministic ordering key for valid steps.

    Wave steps ``6.3.<n>`` / ``6.4.<n>`` sort immediately before their umbrella
    base step (``6.3`` / ``6.4``), so recording waves and optionally closing the
    umbrella step preserves strictly increasing order.
    """
    if not is_valid_step(step):
        raise StateError(f"invalid step identifier: {step!r}")
    wave = WAVE_STEP_RE.match(step)
    if wave:
        return (6, int(wave.group(1)), int(wave.group(2)))
    phase_s, sub_s = step.split(".")
    sub = int(sub_s)
    if step in WAVE_PARENT_STEPS:
        return (int(phase_s), sub, 1_000_000)
    return (int(phase_s), sub, 0)


def next_base_step(step: str) -> str | None:
    """Return the next canonical base step after ``step``, or None at ``8.3``."""
    if step not in BASE_STEP_SET:
        raise StateError(f"cannot auto-advance from non-base step: {step!r}")
    idx = ALL_BASE_STEPS.index(step)
    if idx + 1 >= len(ALL_BASE_STEPS):
        return None
    return ALL_BASE_STEPS[idx + 1]


def initial_state() -> dict[str, Any]:
    """Return the frozen initial STATE.json document (step 0.1 pending)."""
    return {
        "schema_version": SCHEMA_VERSION,
        "plan": PLAN_PATH,
        "current_phase": "0",
        "current_step": "0.1",
        "status": "pending",
        "completed_steps": [],
        "blocked": {"step": None, "reason": None, "needed": None},
        "last_gate": {"command": None, "exit_code": None, "finished_at": None},
        "metrics": {},
        "next_action": "Execute step 0.1",
        "resume_hint": None,
        "last_updated": None,
    }


def _prior_required_base_steps(step: str, completed_set: set[str]) -> list[str]:
    """Return canonical base steps that must already be completed before ``step``."""
    target_key = step_sort_key(step)
    wave = WAVE_STEP_RE.match(step)
    required: list[str] = []
    for base in ALL_BASE_STEPS:
        if step_sort_key(base) >= target_key:
            continue
        # If a Phase 6 section uses wave batches (e.g., 6.3.1, 6.3.2), allow
        # advancing without closing the umbrella 6.3/6.4 step when waves exist.
        if base in WAVE_PARENT_STEPS:
            prefix = f"{base}."
            if any(done.startswith(prefix) for done in completed_set):
                continue
        if wave and base == f"6.{wave.group(1)}":
            continue
        required.append(base)
    return required


def validate_state(state: Any) -> list[str]:
    """Validate a STATE.json object and return a list of error messages."""
    errors: list[str] = []
    if not isinstance(state, dict):
        return ["state root must be a JSON object"]

    expected_keys = set(STATE_REQUIRED_KEYS)
    actual_keys = set(state.keys())
    missing = sorted(expected_keys - actual_keys)
    extra = sorted(actual_keys - expected_keys)
    if missing:
        errors.append(f"missing top-level keys: {missing}")
    if extra:
        errors.append(f"unexpected top-level keys: {extra}")

    if not (_is_exact_int(state.get("schema_version")) and state["schema_version"] == SCHEMA_VERSION):
        errors.append(f"schema_version must be integer {SCHEMA_VERSION}")

    if state.get("plan") != PLAN_PATH:
        errors.append(f"plan must equal {PLAN_PATH!r}")

    phase = state.get("current_phase")
    if not (isinstance(phase, str) and phase in PHASE_STEPS):
        errors.append(f"current_phase must be one of {sorted(PHASE_STEPS, key=int)}")
        phase = None

    step = state.get("current_step")
    step_ok = is_valid_step(step)
    if not step_ok:
        errors.append(f"current_step is invalid: {step!r}")
    elif phase is not None and step_phase(step) != phase:
        errors.append(f"current_step {step!r} does not match current_phase {phase!r}")

    status = state.get("status")
    if status not in VALID_STATUSES:
        errors.append(f"status must be one of {list(VALID_STATUSES)}")

    completed = state.get("completed_steps")
    completed_ok = isinstance(completed, list)
    completed_set: set[str] = set()
    if not completed_ok:
        errors.append("completed_steps must be a list of step strings")
    else:
        prev_key: tuple[int, int, int] | None = None
        for idx, item in enumerate(completed):
            if not is_valid_step(item):
                errors.append(f"completed_steps[{idx}] is invalid: {item!r}")
                continue
            if item in completed_set:
                errors.append(f"completed_steps contains duplicate step: {item!r}")
                continue
            key = step_sort_key(item)
            if prev_key is not None and key <= prev_key:
                errors.append(f"completed_steps is out of order at {item!r}")
            prev_key = key
            completed_set.add(item)

        if step_ok:
            if status == "done":
                if step != "8.3":
                    errors.append("status='done' requires current_step='8.3'")
                if step not in completed_set:
                    errors.append("status='done' requires '8.3' in completed_steps")
            else:
                if step in completed_set:
                    errors.append(
                        f"current_step {step!r} is already in completed_steps while status={status!r}"
                    )
            for req in _prior_required_base_steps(step, completed_set):
                if req not in completed_set:
                    errors.append(
                        f"missing prior completed base step {req!r} before current_step {step!r}"
                    )
            # Completed steps must not lie strictly after current_step.
            cur_key = step_sort_key(step)
            for done in completed_set:
                if step_sort_key(done) > cur_key:
                    errors.append(
                        f"completed step {done!r} lies after current_step {step!r}"
                    )

    blocked = state.get("blocked")
    if not isinstance(blocked, dict):
        errors.append("blocked must be an object")
    else:
        b_missing = sorted(set(BLOCKED_REQUIRED_KEYS) - set(blocked.keys()))
        b_extra = sorted(set(blocked.keys()) - set(BLOCKED_REQUIRED_KEYS))
        if b_missing:
            errors.append(f"blocked missing keys: {b_missing}")
        if b_extra:
            errors.append(f"blocked unexpected keys: {b_extra}")
        if status == "blocked":
            if step_ok and blocked.get("step") != step:
                errors.append(
                    f"blocked.step ({blocked.get('step')!r}) must match current_step ({step!r})"
                )
            if not _is_nonempty_str(blocked.get("reason")):
                errors.append("blocked.reason must be a non-empty string when blocked")
            if not _is_nonempty_str(blocked.get("needed")):
                errors.append("blocked.needed must be a non-empty string when blocked")
        else:
            for k in BLOCKED_REQUIRED_KEYS:
                if blocked.get(k) is not None:
                    errors.append(f"blocked.{k} must be null when status={status!r}")

    last_gate = state.get("last_gate")
    gate_all_none = False
    if not isinstance(last_gate, dict):
        errors.append("last_gate must be an object")
    else:
        g_missing = sorted(set(LAST_GATE_REQUIRED_KEYS) - set(last_gate.keys()))
        g_extra = sorted(set(last_gate.keys()) - set(LAST_GATE_REQUIRED_KEYS))
        if g_missing:
            errors.append(f"last_gate missing keys: {g_missing}")
        if g_extra:
            errors.append(f"last_gate unexpected keys: {g_extra}")
        gate_vals = [last_gate.get(k) for k in LAST_GATE_REQUIRED_KEYS]
        gate_all_none = all(v is None for v in gate_vals)
        if gate_all_none:
            if completed_ok and completed:
                errors.append("last_gate cannot be empty after steps have been completed")
            if status == "done":
                errors.append("last_gate cannot be empty when status='done'")
        else:
            if not _is_nonempty_str(last_gate.get("command")):
                errors.append("last_gate.command must be a non-empty string")
            if not _is_exact_int(last_gate.get("exit_code")):
                errors.append("last_gate.exit_code must be an integer")
            if not _is_valid_iso_utc(last_gate.get("finished_at")):
                errors.append("last_gate.finished_at must be ISO-8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")
            if (
                _is_exact_int(last_gate.get("exit_code"))
                and last_gate["exit_code"] != 0
                and ((status == "done") or (status == "pending" and completed_ok and bool(completed)))
            ):
                errors.append(
                    f"last_gate.exit_code must be 0 when status={status!r} with completed steps"
                )

    if not isinstance(state.get("metrics"), dict):
        errors.append("metrics must be an object")

    if not _is_nonempty_str(state.get("next_action")):
        errors.append("next_action must be a non-empty string")

    resume_hint = state.get("resume_hint")
    if resume_hint is not None and not _is_nonempty_str(resume_hint):
        errors.append("resume_hint must be null or a non-empty string")

    last_updated = state.get("last_updated")
    if last_updated is None:
        if not (completed_ok and not completed and gate_all_none and status == "pending"):
            errors.append("last_updated must be an ISO-8601 UTC timestamp once state advances")
    elif not _is_valid_iso_utc(last_updated):
        errors.append("last_updated must be ISO-8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")

    return errors


def ensure_valid_state(state: Any) -> dict[str, Any]:
    """Validate ``state`` and raise ``StateError`` with all errors if invalid."""
    errors = validate_state(state)
    if errors:
        raise StateError("invalid STATE.json: " + "; ".join(errors))
    return state


def atomic_write_bytes(path: Path, data: bytes) -> None:
    """Atomically write ``data`` to ``path`` via same-dir tempfile + fsync + replace."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{target.name}.", dir=target.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except BaseException:
        try:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
        except OSError:
            pass
        raise
    try:
        dir_fd = os.open(str(target.parent), os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except OSError:
        # Some virtual/sdcard filesystems reject fsync() on directory descriptors.
        pass


def load_state(path: Path = DEFAULT_STATE_PATH) -> dict[str, Any]:
    """Load and strictly validate STATE.json from ``path``."""
    target = Path(path)
    if not target.is_file():
        raise StateError(f"missing state file: {target}")
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise StateError(f"failed to parse state file {target}: {exc}") from exc
    return ensure_valid_state(data)


def save_state(state: Mapping[str, Any], path: Path = DEFAULT_STATE_PATH) -> dict[str, Any]:
    """Validate ``state`` strictly and write it atomically to ``path``."""
    cloned = copy.deepcopy(dict(state))
    ensure_valid_state(cloned)
    payload = (json.dumps(cloned, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    atomic_write_bytes(Path(path), payload)
    return cloned


def record_gate(
    state: Mapping[str, Any],
    *,
    command: str,
    exit_code: int,
    finished_at: str | None = None,
    updated_at: str | None = None,
) -> dict[str, Any]:
    """Return a validated copy of ``state`` with ``last_gate`` updated.

    Does not advance ``current_step``. If ``exit_code`` is non-zero while
    ``status`` is ``pending`` and prior steps exist, ``status`` becomes
    ``in_progress`` so callers must either retry or call ``mark_blocked``.
    """
    updated = copy.deepcopy(dict(state))
    ensure_valid_state(updated)
    if not _is_nonempty_str(command):
        raise StateError("gate command must be a non-empty string")
    if not _is_exact_int(exit_code):
        raise StateError("gate exit_code must be an integer")
    stamp = finished_at or utc_now_iso()
    if not _is_valid_iso_utc(stamp):
        raise StateError(f"invalid finished_at timestamp: {stamp!r}")
    now = updated_at or stamp
    if not _is_valid_iso_utc(now):
        raise StateError(f"invalid updated_at timestamp: {now!r}")

    updated["last_gate"] = {
        "command": command,
        "exit_code": exit_code,
        "finished_at": stamp,
    }
    if exit_code != 0 and updated["status"] in ("pending", "done"):
        updated["status"] = "in_progress"
    updated["last_updated"] = now
    return ensure_valid_state(updated)


def complete_step(
    state: Mapping[str, Any],
    step: str,
    *,
    command: str,
    exit_code: int,
    next_step: str | None = None,
    next_action: str | None = None,
    resume_hint: str | None = None,
    metrics_update: Mapping[str, Any] | None = None,
    finished_at: str | None = None,
    updated_at: str | None = None,
) -> dict[str, Any]:
    """Record a passing gate for ``step`` and advance to the next step.

    Refuses to advance if the gate failed (``exit_code != 0``), if state is
    blocked, if ``step`` is not the active ``current_step``, or if ``next_step``
    moves backward or skips a required base step.
    """
    updated = copy.deepcopy(dict(state))
    ensure_valid_state(updated)

    if updated["status"] == "blocked":
        raise StateError(
            f"cannot complete step {step!r}: state is blocked at {updated['blocked']['step']!r}"
        )
    if step != updated["current_step"]:
        raise StateError(
            f"cannot complete step {step!r}: current_step is {updated['current_step']!r}"
        )
    if not _is_nonempty_str(command):
        raise StateError("gate command must be a non-empty string")
    if not _is_exact_int(exit_code):
        raise StateError("gate exit_code must be an integer")
    if exit_code != 0:
        raise StateError(
            f"refusing to complete step {step!r}: exit gate failed with exit_code={exit_code}"
        )

    stamp = finished_at or utc_now_iso()
    now = updated_at or stamp
    if not _is_valid_iso_utc(stamp):
        raise StateError(f"invalid finished_at timestamp: {stamp!r}")
    if not _is_valid_iso_utc(now):
        raise StateError(f"invalid updated_at timestamp: {now!r}")

    updated["completed_steps"].append(step)
    updated["last_gate"] = {
        "command": command,
        "exit_code": 0,
        "finished_at": stamp,
    }
    if metrics_update:
        if not isinstance(metrics_update, Mapping):
            raise StateError("metrics_update must be a mapping")
        updated["metrics"].update(copy.deepcopy(dict(metrics_update)))

    if step == "8.3":
        if next_step is not None and next_step != "8.3":
            raise StateError("step '8.3' is final; next_step must be None or '8.3'")
        updated["current_phase"] = "8"
        updated["current_step"] = "8.3"
        updated["status"] = "done"
        updated["next_action"] = next_action or "All phases complete; ready for final acceptance"
    else:
        resolved_next = next_step if next_step is not None else next_base_step(step)
        if not is_valid_step(resolved_next):
            raise StateError(f"invalid next_step: {resolved_next!r}")
        if step_sort_key(resolved_next) <= step_sort_key(step):
            raise StateError(
                f"next_step {resolved_next!r} must follow completed step {step!r}"
            )
        updated["current_phase"] = step_phase(resolved_next)
        updated["current_step"] = resolved_next
        updated["status"] = "pending"
        if next_action is not None:
            updated["next_action"] = next_action
        elif step in CHECKPOINT_STEPS:
            updated["next_action"] = (
                f"Await user review of checkpoint {step}, then execute step {resolved_next}"
            )
        else:
            updated["next_action"] = f"Execute step {resolved_next}"

    if resume_hint is not None:
        updated["resume_hint"] = resume_hint
    updated["last_updated"] = now
    return ensure_valid_state(updated)


def mark_blocked(
    state: Mapping[str, Any],
    *,
    step: str,
    reason: str,
    needed: str,
    command: str | None = None,
    exit_code: int | None = None,
    finished_at: str | None = None,
    next_action: str | None = None,
    resume_hint: str | None = None,
    updated_at: str | None = None,
) -> dict[str, Any]:
    """Return a validated copy of ``state`` marked blocked at ``step``."""
    updated = copy.deepcopy(dict(state))
    ensure_valid_state(updated)
    if step != updated["current_step"]:
        raise StateError(
            f"cannot block step {step!r}: current_step is {updated['current_step']!r}"
        )
    if not _is_nonempty_str(reason):
        raise StateError("blocked reason must be a non-empty string")
    if not _is_nonempty_str(needed):
        raise StateError("blocked needed decision/action must be a non-empty string")
    if (command is None) != (exit_code is None):
        raise StateError("command and exit_code must either both be provided or both be None")

    now = updated_at or finished_at or utc_now_iso()
    if not _is_valid_iso_utc(now):
        raise StateError(f"invalid updated_at timestamp: {now!r}")

    if command is not None and exit_code is not None:
        if not _is_nonempty_str(command):
            raise StateError("gate command must be a non-empty string")
        if not _is_exact_int(exit_code):
            raise StateError("gate exit_code must be an integer")
        stamp = finished_at or now
        if not _is_valid_iso_utc(stamp):
            raise StateError(f"invalid finished_at timestamp: {stamp!r}")
        updated["last_gate"] = {
            "command": command,
            "exit_code": exit_code,
            "finished_at": stamp,
        }

    updated["status"] = "blocked"
    updated["blocked"] = {"step": step, "reason": reason, "needed": needed}
    updated["next_action"] = next_action or f"Blocked at step {step}: {needed}"
    if resume_hint is not None:
        updated["resume_hint"] = resume_hint
    updated["last_updated"] = now
    return ensure_valid_state(updated)


def clear_blocked(
    state: Mapping[str, Any],
    *,
    resume_status: str = "in_progress",
    next_action: str | None = None,
    resume_hint: str | None = None,
    updated_at: str | None = None,
) -> dict[str, Any]:
    """Clear an active blocker and return a validated copy of ``state``."""
    updated = copy.deepcopy(dict(state))
    ensure_valid_state(updated)
    if updated["status"] != "blocked":
        raise StateError("cannot clear blocker: state is not blocked")
    if resume_status not in ("pending", "in_progress"):
        raise StateError("resume_status must be 'pending' or 'in_progress'")
    if (
        resume_status == "pending"
        and updated["completed_steps"]
        and updated["last_gate"]["exit_code"] != 0
    ):
        raise StateError(
            "cannot resume to 'pending' while last_gate.exit_code is non-zero; use 'in_progress'"
        )
    now = updated_at or utc_now_iso()
    if not _is_valid_iso_utc(now):
        raise StateError(f"invalid updated_at timestamp: {now!r}")

    updated["status"] = resume_status
    updated["blocked"] = {"step": None, "reason": None, "needed": None}
    updated["next_action"] = next_action or f"Resume step {updated['current_step']}"
    if resume_hint is not None:
        updated["resume_hint"] = resume_hint
    updated["last_updated"] = now
    return ensure_valid_state(updated)


def validate_anomaly(event: Any) -> list[str]:
    """Validate a single ANOMALIES.jsonl event object."""
    errors: list[str] = []
    if not isinstance(event, dict):
        return ["anomaly event must be a JSON object"]

    expected = set(ANOMALY_REQUIRED_KEYS)
    actual = set(event.keys())
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing:
        errors.append(f"missing anomaly keys: {missing}")
    if extra:
        errors.append(f"unexpected anomaly keys: {extra}")

    for field in ("id", "source_ref", "kind", "detail", "evidence", "resolution"):
        if not _is_nonempty_str(event.get(field)):
            errors.append(f"anomaly.{field} must be a non-empty string")

    if not _is_valid_iso_utc(event.get("timestamp")):
        errors.append("anomaly.timestamp must be ISO-8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")

    phase = event.get("phase")
    step = event.get("step")
    if not (isinstance(phase, str) and phase in PHASE_STEPS):
        errors.append(f"anomaly.phase must be one of {sorted(PHASE_STEPS, key=int)}")
        phase = None
    if not is_valid_step(step):
        errors.append(f"anomaly.step is invalid: {step!r}")
    elif phase is not None and step_phase(step) != phase:
        errors.append(f"anomaly.step {step!r} does not match phase {phase!r}")

    if event.get("source_family") not in KNOWN_SOURCE_FAMILIES:
        errors.append(
            f"anomaly.source_family must be one of {list(KNOWN_SOURCE_FAMILIES)}"
        )

    if event.get("disposition") not in VALID_DISPOSITIONS:
        errors.append(f"anomaly.disposition must be one of {list(VALID_DISPOSITIONS)}")

    linked_uid = event.get("linked_uid")
    if linked_uid is not None and not _is_nonempty_str(linked_uid):
        errors.append("anomaly.linked_uid must be null or a non-empty string")

    return errors


def load_anomalies(path: Path = DEFAULT_ANOMALIES_PATH) -> list[dict[str, Any]]:
    """Load and strictly validate all events from an ANOMALIES.jsonl file."""
    target = Path(path)
    if not target.is_file():
        raise StateError(f"missing anomalies file: {target}")
    events: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for lineno, raw_line in enumerate(target.read_text(encoding="utf-8").splitlines(), 1):
        if not raw_line.strip():
            continue
        try:
            event = json.loads(raw_line)
        except json.JSONDecodeError as exc:
            raise StateError(f"{target}:{lineno}: invalid JSON: {exc}") from exc
        errors = validate_anomaly(event)
        if errors:
            raise StateError(f"{target}:{lineno}: " + "; ".join(errors))
        eid = event["id"]
        if eid in seen_ids:
            raise StateError(f"{target}:{lineno}: duplicate anomaly id {eid!r}")
        seen_ids.add(eid)
        events.append(event)
    return events


def append_anomaly(
    event: Mapping[str, Any],
    path: Path = DEFAULT_ANOMALIES_PATH,
) -> dict[str, Any]:
    """Validate and atomically append one event to ``ANOMALIES.jsonl``."""
    target = Path(path)
    cloned = copy.deepcopy(dict(event))
    errors = validate_anomaly(cloned)
    if errors:
        raise StateError("invalid anomaly event: " + "; ".join(errors))

    existing_events = load_anomalies(target) if target.is_file() else []
    if any(item["id"] == cloned["id"] for item in existing_events):
        raise StateError(f"duplicate anomaly id: {cloned['id']!r}")

    existing_text = target.read_text(encoding="utf-8") if target.is_file() else ""
    if existing_text and not existing_text.endswith("\n"):
        existing_text += "\n"
    line = json.dumps(cloned, ensure_ascii=False, separators=(",", ":")) + "\n"
    atomic_write_bytes(target, (existing_text + line).encode("utf-8"))
    return cloned


def anomaly_counts(events: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    """Return total and per-disposition counts for anomaly events."""
    counts = Counter(str(item.get("disposition")) for item in events)
    return {
        "total": len(events),
        "open": counts.get("open", 0),
        "resolved": counts.get("resolved", 0),
        "accepted": counts.get("accepted", 0),
        "excluded": counts.get("excluded", 0),
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate and inspect Namdev pipeline STATE.json and ANOMALIES.jsonl."
    )
    parser.add_argument(
        "--state",
        type=Path,
        default=DEFAULT_STATE_PATH,
        help="Path to STATE.json (default: scripts/namdev/logs/STATE.json)",
    )
    parser.add_argument(
        "--anomalies",
        type=Path,
        default=None,
        help="Path to ANOMALIES.jsonl (default: scripts/namdev/logs/ANOMALIES.jsonl)",
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate STATE.json (and ANOMALIES.jsonl when present or default)",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="Print compact JSON summary of current state and anomalies",
    )
    args = parser.parse_args(argv)

    if not args.validate and not args.summary:
        args.validate = True

    anomalies_path = (
        args.anomalies
        if args.anomalies is not None
        else (DEFAULT_ANOMALIES_PATH if args.state == DEFAULT_STATE_PATH else None)
    )

    try:
        state = load_state(args.state)
        events: list[dict[str, Any]] | None = None
        if anomalies_path is not None:
            events = load_anomalies(anomalies_path)
    except StateError as exc:
        print(f"STATE ERROR: {exc}", file=sys.stderr)
        return 1

    if args.validate:
        extra = ""
        if events is not None:
            c = anomaly_counts(events)
            extra = f"; anomalies={c['total']} (open={c['open']}, accepted={c['accepted']}, resolved={c['resolved']}, excluded={c['excluded']})"
        print(
            f"State check: PASS (phase={state['current_phase']}, step={state['current_step']}, "
            f"status={state['status']}, completed={len(state['completed_steps'])}{extra})"
        )

    if args.summary:
        summary: dict[str, Any] = {
            "phase": state["current_phase"],
            "step": state["current_step"],
            "status": state["status"],
            "completed_count": len(state["completed_steps"]),
            "last_gate_exit_code": state["last_gate"]["exit_code"],
            "next_action": state["next_action"],
        }
        if events is not None:
            summary["anomalies"] = anomaly_counts(events)
        print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
