#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for scripts/namdev/state.py."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

NAMDEV_DIR = Path(__file__).resolve().parents[1]
if str(NAMDEV_DIR) not in sys.path:
    sys.path.insert(0, str(NAMDEV_DIR))

import state as st  # noqa: E402


def _sample_anomaly(aid: str = "ANOM-1.1-001", **overrides: object) -> dict[str, object]:
    event: dict[str, object] = {
        "id": aid,
        "timestamp": "2027-01-01T11:15:00Z",
        "phase": "1",
        "step": "1.1",
        "source_family": "pipeline",
        "source_ref": "scripts/namdev/state.py",
        "kind": "test_event",
        "detail": "Synthetic unit test anomaly.",
        "evidence": "Unit test fixture.",
        "disposition": "accepted",
        "resolution": "Fixture only.",
        "linked_uid": None,
    }
    event.update(overrides)
    return event


class StateModuleTests(unittest.TestCase):
    def test_repo_live_state_and_anomalies_validate(self) -> None:
        live = st.load_state(st.DEFAULT_STATE_PATH)
        self.assertEqual(live["schema_version"], 1)
        self.assertEqual(live["plan"], st.PLAN_PATH)
        events = st.load_anomalies(st.DEFAULT_ANOMALIES_PATH)
        self.assertGreaterEqual(len(events), 9)
        self.assertEqual(st.main(["--validate"]), 0)

    def test_initial_state_is_valid_and_progresses(self) -> None:
        s0 = st.initial_state()
        self.assertEqual(st.validate_state(s0), [])

        s1 = st.complete_step(
            s0,
            "0.1",
            command="baseline audit",
            exit_code=0,
            finished_at="2027-01-01T10:00:00Z",
        )
        self.assertEqual(s1["completed_steps"], ["0.1"])
        self.assertEqual(s1["current_step"], "0.2")
        self.assertEqual(s1["status"], "pending")
        self.assertEqual(s1["last_gate"]["exit_code"], 0)

    def test_refuses_to_advance_on_failed_gate(self) -> None:
        s0 = st.initial_state()
        with self.assertRaisesRegex(st.StateError, "exit gate failed"):
            st.complete_step(s0, "0.1", command="check", exit_code=1)
        # Original dict must remain unmodified.
        self.assertEqual(s0["completed_steps"], [])
        self.assertEqual(s0["current_step"], "0.1")

        # Bool is not accepted as exit_code int.
        with self.assertRaisesRegex(st.StateError, "integer"):
            st.complete_step(s0, "0.1", command="check", exit_code=False)  # type: ignore[arg-type]

    def test_refuses_skipped_step_and_out_of_order_state(self) -> None:
        s0 = st.initial_state()
        with self.assertRaisesRegex(st.StateError, "current_step"):
            st.complete_step(s0, "0.2", command="check", exit_code=0)

        with self.assertRaisesRegex(st.StateError, "missing prior completed base step"):
            st.complete_step(s0, "0.1", command="check", exit_code=0, next_step="0.3")

        with self.assertRaisesRegex(st.StateError, "must follow"):
            st.complete_step(s0, "0.1", command="check", exit_code=0, next_step="0.1")

        bad = st.initial_state()
        bad["completed_steps"] = ["0.2", "0.1"]
        bad["current_step"] = "0.3"
        bad["last_gate"] = {
            "command": "ok",
            "exit_code": 0,
            "finished_at": "2027-01-01T10:00:00Z",
        }
        bad["last_updated"] = "2027-01-01T10:00:00Z"
        errs = st.validate_state(bad)
        self.assertTrue(any("out of order" in e for e in errs), errs)

    def test_refuses_pending_state_with_nonzero_last_gate(self) -> None:
        s1 = st.complete_step(
            st.initial_state(),
            "0.1",
            command="ok",
            exit_code=0,
            finished_at="2027-01-01T10:00:00Z",
        )
        # record_gate with failure moves pending -> in_progress (cannot stay pending).
        s_retry = st.record_gate(
            s1,
            command="failing check",
            exit_code=2,
            finished_at="2027-01-01T10:05:00Z",
        )
        self.assertEqual(s_retry["status"], "in_progress")
        self.assertEqual(s_retry["last_gate"]["exit_code"], 2)

        tampered = dict(s_retry)
        tampered["status"] = "pending"
        errs = st.validate_state(tampered)
        self.assertTrue(any("exit_code must be 0" in e for e in errs), errs)

    def test_blocked_step_lifecycle_and_refusal(self) -> None:
        s1 = st.complete_step(
            st.initial_state(),
            "0.1",
            command="ok",
            exit_code=0,
            finished_at="2027-01-01T10:00:00Z",
        )
        sb = st.mark_blocked(
            s1,
            step="0.2",
            reason="Missing witness PDF",
            needed="User decision on fallback witness",
            command="probe",
            exit_code=1,
            finished_at="2027-01-01T10:10:00Z",
        )
        self.assertEqual(sb["status"], "blocked")
        self.assertEqual(sb["blocked"]["step"], "0.2")

        with self.assertRaisesRegex(st.StateError, "blocked"):
            st.complete_step(sb, "0.2", command="ok", exit_code=0)

        with self.assertRaisesRegex(st.StateError, "non-zero"):
            st.clear_blocked(sb, resume_status="pending")

        sr = st.clear_blocked(sb, resume_status="in_progress")
        self.assertEqual(sr["status"], "in_progress")
        self.assertEqual(sr["blocked"], {"step": None, "reason": None, "needed": None})

        s2 = st.complete_step(
            sr,
            "0.2",
            command="probe ok",
            exit_code=0,
            finished_at="2027-01-01T10:20:00Z",
        )
        self.assertEqual(s2["current_step"], "0.3")
        self.assertEqual(s2["completed_steps"], ["0.1", "0.2"])

    def test_phase_6_wave_step_progression(self) -> None:
        s = st.initial_state()
        for step in st.ALL_BASE_STEPS:
            if step == "6.3":
                break
            nxt = "6.3.1" if step == "6.2" else None
            s = st.complete_step(
                s,
                step,
                command=f"gate {step}",
                exit_code=0,
                next_step=nxt,
                finished_at="2027-01-01T10:00:00Z",
            )
        self.assertEqual(s["current_step"], "6.3.1")
        s = st.complete_step(
            s,
            "6.3.1",
            command="wave 1",
            exit_code=0,
            next_step="6.3.2",
            finished_at="2027-01-01T10:01:00Z",
        )
        s = st.complete_step(
            s,
            "6.3.2",
            command="wave 2",
            exit_code=0,
            next_step="6.4",
            finished_at="2027-01-01T10:02:00Z",
        )
        self.assertEqual(s["current_step"], "6.4")
        self.assertEqual(st.validate_state(s), [])

        # Final completion sets status='done' at step 8.3.
        for step in ("6.4", "6.5", "7.1", "7.2", "7.3", "7.4", "7.5", "8.1", "8.2", "8.3"):
            s = st.complete_step(
                s,
                step,
                command=f"gate {step}",
                exit_code=0,
                finished_at="2027-01-01T10:10:00Z",
            )
        self.assertEqual(s["status"], "done")
        self.assertEqual(s["current_step"], "8.3")
        self.assertIn("8.3", s["completed_steps"])

    def test_atomic_save_recovers_from_replace_and_fsync_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "STATE.json"
            good = st.complete_step(
                st.initial_state(),
                "0.1",
                command="ok",
                exit_code=0,
                finished_at="2027-01-01T10:00:00Z",
            )
            st.save_state(good, path)
            original_bytes = path.read_bytes()

            candidate = st.complete_step(
                good,
                "0.2",
                command="ok",
                exit_code=0,
                finished_at="2027-01-01T10:05:00Z",
            )

            # Simulate crash during os.replace: original intact, no temp files left.
            with mock.patch("state.os.replace", side_effect=OSError("simulated replace failure")):
                with self.assertRaisesRegex(OSError, "simulated replace failure"):
                    st.save_state(candidate, path)
            self.assertEqual(path.read_bytes(), original_bytes)
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["STATE.json"])

            # Simulate crash during os.fsync: original intact, no temp files left.
            with mock.patch("state.os.fsync", side_effect=OSError("simulated fsync failure")):
                with self.assertRaisesRegex(OSError, "simulated fsync failure"):
                    st.save_state(candidate, path)
            self.assertEqual(path.read_bytes(), original_bytes)
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["STATE.json"])

            # Refusal to overwrite valid file with invalid state.
            invalid = dict(candidate)
            invalid["schema_version"] = True
            with self.assertRaises(st.StateError):
                st.save_state(invalid, path)
            self.assertEqual(path.read_bytes(), original_bytes)
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["STATE.json"])

            # Normal save succeeds and persists cleanly.
            st.save_state(candidate, path)
            reloaded = st.load_state(path)
            self.assertEqual(reloaded["current_step"], "0.3")

    def test_append_anomaly_atomic_and_rejects_duplicates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ANOMALIES.jsonl"
            ev1 = _sample_anomaly("ANOM-1.1-001")
            ev2 = _sample_anomaly("ANOM-1.1-002", disposition="open")
            st.append_anomaly(ev1, path)
            before = path.read_bytes()

            with self.assertRaisesRegex(st.StateError, "duplicate anomaly id"):
                st.append_anomaly(ev1, path)
            self.assertEqual(path.read_bytes(), before)

            with self.assertRaises(st.StateError):
                st.append_anomaly(_sample_anomaly("ANOM-1.1-003", disposition="bogus"), path)
            self.assertEqual(path.read_bytes(), before)

            with mock.patch("state.os.replace", side_effect=OSError("disk full")):
                with self.assertRaisesRegex(OSError, "disk full"):
                    st.append_anomaly(ev2, path)
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["ANOMALIES.jsonl"])

            st.append_anomaly(ev2, path)
            loaded = st.load_anomalies(path)
            self.assertEqual([e["id"] for e in loaded], ["ANOM-1.1-001", "ANOM-1.1-002"])
            self.assertEqual(
                st.anomaly_counts(loaded),
                {"total": 2, "open": 1, "resolved": 0, "accepted": 1, "excluded": 0},
            )

    def test_cli_validate_and_summary(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            state_path = Path(tmp) / "STATE.json"
            anom_path = Path(tmp) / "ANOMALIES.jsonl"
            st.save_state(st.initial_state(), state_path)
            st.append_anomaly(_sample_anomaly(), anom_path)
            self.assertEqual(
                st.main(["--state", str(state_path), "--anomalies", str(anom_path), "--validate", "--summary"]),
                0,
            )

            # Corrupt state fails CLI cleanly.
            state_path.write_text("{not-json", encoding="utf-8")
            self.assertEqual(
                st.main(["--state", str(state_path), "--anomalies", str(anom_path), "--validate"]),
                1,
            )

    def test_temp_dir_fsync_unsupported_does_not_fail_write(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "STATE.json"
            real_fsync = os.fsync

            def selective_fsync(fd: int) -> None:
                mode = os.fstat(fd).st_mode
                if (mode & 0o170000) == 0o040000:
                    raise OSError(22, "Invalid argument")
                real_fsync(fd)

            with mock.patch("state.os.fsync", side_effect=selective_fsync):
                st.save_state(st.initial_state(), path)
            self.assertEqual(st.load_state(path)["current_step"], "0.1")


if __name__ == "__main__":
    unittest.main()
