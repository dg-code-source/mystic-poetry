#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Export all published works into a single gzipped JSONL file for bulk RAG/AI use.

Handles flat JSON manifests, sharded manifest indexes (sant-namdev), and Saami
JS chapter chunks transparently.

Writes to --out-dir (default: .cache/release_export):
  - corpus.jsonl.gz   (one self-contained work JSON per line, with canonical_url & license)
  - SHA256SUMS.txt
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = "https://dg-code-source.github.io/mystic-poetry/"
LICENSE_NOTE = (
    "Public-domain original verses; freshly authored Hindi/English glosses, "
    "translations, and commentary. Cite with uid, source_ref, and canonical_url."
)


def _strip_query(url: str) -> str:
    return url.split("?", 1)[0]


def _load_work_chunk(rel_path: str) -> dict:
    raw = (ROOT / rel_path).read_text(encoding="utf-8")
    if rel_path.endswith(".json"):
        return json.loads(raw)
    # JS assignment wrapper (e.g., Saami chapters: window.SAAMI_CHAPTER_DATA = {...};)
    m = re.search(r"=\s*(\{.*\})\s*;?\s*$", raw, re.S)
    if not m:
        raise RuntimeError(f"Could not parse JS chunk object from {rel_path}")
    return json.loads(m.group(1))


def _iter_manifest_entries(manifest_rel: str) -> list[dict]:
    doc = json.loads((ROOT / _strip_query(manifest_rel)).read_text(encoding="utf-8"))
    if isinstance(doc, list):
        return doc
    if isinstance(doc, dict) and doc.get("kind") == "poet_manifest_index":
        out: list[dict] = []
        for shard in doc.get("shards", []):
            shard_rel = _strip_query(shard["url"])
            sdoc = json.loads((ROOT / shard_rel).read_text(encoding="utf-8"))
            if isinstance(sdoc, list):
                out.extend(sdoc)
            elif isinstance(sdoc, dict):
                out.extend(sdoc.get("entries") or sdoc.get("works") or sdoc.get("items") or [])
        return out
    raise RuntimeError(f"Unsupported manifest structure in {manifest_rel}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=ROOT / ".cache" / "release_export",
        help="Output directory (default: .cache/release_export)",
    )
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    catalog = json.loads((ROOT / "data" / "site" / "catalog.json").read_text(encoding="utf-8"))
    report = json.loads((ROOT / "data" / "site" / "site_report.json").read_text(encoding="utf-8"))

    out_gz = args.out_dir / "corpus.jsonl.gz"
    count = 0
    with gzip.open(out_gz, "wt", encoding="utf-8", compresslevel=9) as fh:
        for poet in catalog["poets"]:
            pid = poet["id"]
            entries = _iter_manifest_entries(poet["manifest_url"])
            for entry in entries:
                chunk_raw = entry.get("chunk") or f"data/site/poets/{pid}/works/{entry['uid']}.json"
                rel_chunk = _strip_query(chunk_raw)
                work = _load_work_chunk(rel_chunk)
                genre = entry.get("genre") or work.get("genre", "")
                wid = entry.get("id") or work.get("id", "")
                record = {
                    **work,
                    "uid": entry.get("uid") or work.get("uid"),
                    "poet": pid,
                    "canonical_url": f"{BASE_URL}#/{pid}/{genre}-{wid}",
                    "static_chunk_url": BASE_URL + rel_chunk,
                    "license": LICENSE_NOTE,
                }
                fh.write(json.dumps(record, ensure_ascii=False) + "\n")
                count += 1

    expected = int(report["counts"]["works"])
    if count != expected:
        raise RuntimeError(f"Exported {count} works != site_report expected {expected}")

    sha = hashlib.sha256(out_gz.read_bytes()).hexdigest()
    (args.out_dir / "SHA256SUMS.txt").write_text(f"{sha}  corpus.jsonl.gz\n", encoding="utf-8")
    print(f"Exported {count} works -> {out_gz} ({out_gz.stat().st_size} bytes, sha256={sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
