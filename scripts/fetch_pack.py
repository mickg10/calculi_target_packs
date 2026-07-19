#!/usr/bin/env python3
"""Fetch exact release objects for one pack and verify their SHA-256."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "mickg10/calculi_target_packs"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def executable(name: str, fallback: str) -> str:
    candidate = shutil.which(name)
    if candidate:
        return candidate
    if Path(fallback).is_file():
        return fallback
    raise SystemExit(f"required executable not found: {name}")


def safe_extract_tar_zst(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="calculi-unpack-") as temp_dir:
        tar_path = Path(temp_dir) / "pack.tar"
        with tar_path.open("wb") as output:
            subprocess.run([executable("zstd", "/opt/homebrew/bin/zstd"), "-dc", str(archive)], stdout=output, check=True)
        with tarfile.open(tar_path, "r:") as tf:
            for member in tf.getmembers():
                candidate = Path(member.name)
                if candidate.is_absolute() or ".." in candidate.parts:
                    raise SystemExit(f"unsafe archive member: {member.name}")
            tf.extractall(destination)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("pack_id")
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--extract", action="store_true")
    args = parser.parse_args()

    index = json.loads((ROOT / "packs" / "index.json").read_text(encoding="utf-8"))
    record = next((item for item in index["packs"] if item["pack_id"] == args.pack_id), None)
    if record is None:
        raise SystemExit(f"unknown pack: {args.pack_id}")
    manifest = json.loads((ROOT / record["manifest_path"]).read_text(encoding="utf-8"))
    args.dest.mkdir(parents=True, exist_ok=True)
    gh = executable("gh", "/opt/homebrew/bin/gh")
    for obj in manifest["objects"]:
        local = args.dest / obj["asset_name"]
        if not local.is_file() or local.stat().st_size != int(obj["bytes"]) or sha256(local) != obj["sha256"]:
            if local.exists():
                local.unlink()
            subprocess.run(
                [gh, "release", "download", obj["release_tag"], "--repo", REPOSITORY, "--pattern", obj["asset_name"], "--dir", str(args.dest)],
                check=True,
            )
        if local.stat().st_size != int(obj["bytes"]) or sha256(local) != obj["sha256"]:
            raise SystemExit(f"download identity mismatch: {local}")
        print(f"verified {local.name}")
        if args.extract and obj["format"] == "tar.zst":
            safe_extract_tar_zst(local, args.dest / args.pack_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
