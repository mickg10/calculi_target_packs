#!/usr/bin/env python3
"""Fetch exact release objects for one pack and verify their SHA-256."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
from pathlib import Path
from typing import Mapping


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


def decompress_zstd(archive: Path, output: Path) -> None:
    with output.open("wb") as stream:
        subprocess.run(
            [executable("zstd", "/opt/homebrew/bin/zstd"), "-dc", str(archive)],
            stdout=stream,
            check=True,
        )


def verify_unpacked_identity(obj: Mapping[str, object], unpacked: Path) -> None:
    expected_sha = obj.get("unpacked_sha256")
    expected_bytes = obj.get("unpacked_bytes")
    if expected_sha is None and expected_bytes is None:
        return
    if not isinstance(expected_sha, str) or not isinstance(expected_bytes, int):
        raise SystemExit("manifest must provide unpacked_sha256 and unpacked_bytes together")
    if unpacked.stat().st_size != expected_bytes or sha256(unpacked) != expected_sha:
        raise SystemExit(f"unpacked identity mismatch: {unpacked}")


def safe_extract_tar(
    tar_path: Path,
    destination: Path,
    expected_member_count: int | None = None,
) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    with tarfile.open(tar_path, "r:") as tf:
        members = tf.getmembers()
        if not members:
            raise SystemExit("refusing to extract an empty tar archive")
        archive_root = Path(members[0].name)
        if not members[0].isdir() or len(archive_root.parts) != 1:
            raise SystemExit("tar archive lacks one normalized top-level directory")
        archive_root_name = archive_root.parts[0]
        if expected_member_count is not None:
            # build_archive.py adds one normalized top-level directory in
            # addition to the reported source-tree member count.
            if len(members) != expected_member_count + 1:
                raise SystemExit(
                    "tar member-count mismatch: "
                    f"expected {expected_member_count + 1}, got {len(members)}"
                )
        seen: set[str] = set()
        root = destination.resolve()
        for member in members:
            candidate = Path(member.name)
            if (
                candidate.is_absolute()
                or ".." in candidate.parts
                or not candidate.parts
                or candidate.parts[0] != archive_root_name
                or not (member.isdir() or member.isfile())
            ):
                raise SystemExit(f"unsafe archive member: {member.name}")
            normalized_name = candidate.as_posix()
            if normalized_name in seen:
                raise SystemExit(f"duplicate archive member: {member.name}")
            seen.add(normalized_name)
            target = destination.joinpath(*candidate.parts)
            resolved_parent = target.parent.resolve()
            if resolved_parent != root and root not in resolved_parent.parents:
                raise SystemExit(f"archive member escapes destination: {member.name}")
            if member.isdir():
                if target.is_symlink() or (target.exists() and not target.is_dir()):
                    raise SystemExit(f"unsafe pre-existing extraction path: {target}")
                target.mkdir(parents=True, exist_ok=True)
                os.chmod(target, member.mode & 0o777)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists() or target.is_symlink():
                raise SystemExit(f"refusing to overwrite extracted member: {target}")
            source = tf.extractfile(member)
            if source is None:
                raise SystemExit(f"could not read archive member: {member.name}")
            with source, target.open("wb") as output:
                shutil.copyfileobj(source, output)
            os.chmod(target, member.mode & 0o777)
    return destination / archive_root_name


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
        requires_unpacked = (
            obj.get("unpacked_sha256") is not None
            or obj.get("unpacked_bytes") is not None
        )
        if requires_unpacked or (args.extract and obj["format"] == "tar.zst"):
            if not str(obj["format"]).endswith(".zst"):
                raise SystemExit(
                    f"unpacked verification is unsupported for format: {obj['format']}"
                )
            with tempfile.TemporaryDirectory(prefix="calculi-unpack-") as temp_dir:
                unpacked = Path(temp_dir) / "unpacked"
                decompress_zstd(local, unpacked)
                verify_unpacked_identity(obj, unpacked)
                if requires_unpacked:
                    print(f"verified unpacked identity for {local.name}")
                if args.extract and obj["format"] == "tar.zst":
                    member_count = obj.get("member_count")
                    if member_count is not None and not isinstance(member_count, int):
                        raise SystemExit("manifest member_count must be an integer")
                    extracted_root = safe_extract_tar(
                        unpacked,
                        args.dest,
                        member_count,
                    )
                    print(f"extracted {extracted_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
