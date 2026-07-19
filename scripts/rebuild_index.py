#!/usr/bin/env python3
"""Rebuild or verify the SHA-bound pack index."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKS = ROOT / "packs"
INDEX = PACKS / "index.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build() -> dict:
    records = []
    for manifest_path in sorted(PACKS.glob("*/manifest.json")):
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        records.append(
            {
                "pack_id": manifest["pack_id"],
                "title": manifest["title"],
                "status": manifest["status"],
                "manifest_path": manifest_path.relative_to(ROOT).as_posix(),
                "manifest_sha256": sha256(manifest_path),
                "object_count": len(manifest["objects"]),
            }
        )
    return {"schema": "calculi_target_pack_index_v1", "packs": records}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rendered = json.dumps(build(), indent=2, sort_keys=True) + "\n"
    if args.check:
        if not INDEX.is_file() or INDEX.read_text(encoding="utf-8") != rendered:
            raise SystemExit("packs/index.json is stale")
        print("pack index: current")
    else:
        INDEX.write_text(rendered, encoding="utf-8")
        print(f"wrote {INDEX}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
