#!/usr/bin/env python3
"""Build a deterministic tar.zst target-pack archive."""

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


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def zstd_binary() -> str:
    for candidate in (shutil.which("zstd"), "/opt/homebrew/bin/zstd"):
        if candidate and Path(candidate).is_file():
            return str(candidate)
    raise SystemExit("zstd executable not found")


def archive_members(source: Path) -> list[Path]:
    members = []
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if ".git" in relative.parts or path.name == ".DS_Store":
            continue
        members.append(path)
    return sorted(members, key=lambda item: item.relative_to(source).as_posix())


def normalized_info(tf: tarfile.TarFile, path: Path, arcname: str) -> tarfile.TarInfo:
    info = tf.gettarinfo(str(path), arcname=arcname)
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    info.mtime = 0
    if info.isdir():
        info.mode = 0o755
    elif info.isfile():
        info.mode = 0o755 if os.access(path, os.X_OK) else 0o644
    return info


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    source = args.source.resolve()
    if not source.is_dir():
        raise SystemExit(f"source is not a directory: {source}")
    members = archive_members(source)
    if not members:
        raise SystemExit("refusing to create an empty pack")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="calculi-pack-") as temp_dir:
        tar_path = Path(temp_dir) / "pack.tar"
        with tarfile.open(tar_path, "w", format=tarfile.PAX_FORMAT) as tf:
            root_info = tarfile.TarInfo(args.prefix.rstrip("/") + "/")
            root_info.type = tarfile.DIRTYPE
            root_info.mode = 0o755
            root_info.uid = root_info.gid = 0
            root_info.uname = root_info.gname = ""
            root_info.mtime = 0
            tf.addfile(root_info)
            for path in members:
                relative = path.relative_to(source).as_posix()
                arcname = f"{args.prefix.rstrip('/')}/{relative}"
                info = normalized_info(tf, path, arcname)
                if info.isfile():
                    with path.open("rb") as handle:
                        tf.addfile(info, handle)
                else:
                    tf.addfile(info)
        subprocess.run(
            [zstd_binary(), "-19", "-T1", "--no-progress", "-f", str(tar_path), "-o", str(args.output)],
            check=True,
        )
        report = {
            "schema": "calculi_deterministic_archive_report_v1",
            "prefix": args.prefix,
            "member_count": len(members),
            "tar_bytes": tar_path.stat().st_size,
            "tar_sha256": sha256(tar_path),
            "archive_bytes": args.output.stat().st_size,
            "archive_sha256": sha256(args.output),
        }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
