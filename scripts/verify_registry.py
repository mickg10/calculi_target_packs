#!/usr/bin/env python3
"""Fail-closed verifier for the target-pack registry and downloaded objects."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HEX64 = re.compile(r"^[0-9a-f]{64}$")
HEX40 = re.compile(r"^[0-9a-f]{40}$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--assets-dir", type=Path)
    args = parser.parse_args()

    index_path = ROOT / "packs" / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    require(index.get("schema") == "calculi_target_pack_index_v1", "bad index schema")
    seen_packs: set[str] = set()
    seen_assets: dict[str, tuple[int, str]] = {}
    object_count = 0
    for record in index.get("packs", []):
        pack_id = record["pack_id"]
        require(pack_id not in seen_packs, f"duplicate pack_id: {pack_id}")
        seen_packs.add(pack_id)
        manifest_path = ROOT / record["manifest_path"]
        require(manifest_path.is_file(), f"missing manifest: {manifest_path}")
        require(sha256(manifest_path) == record["manifest_sha256"], f"manifest hash mismatch: {pack_id}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        require(manifest.get("schema") == "calculi_target_pack_v1", f"bad manifest schema: {pack_id}")
        require(manifest.get("pack_id") == pack_id, f"manifest ID mismatch: {pack_id}")
        require(HEX40.fullmatch(manifest["source"]["commit"]) is not None, f"bad source commit: {pack_id}")
        require(len(manifest.get("objects", [])) == record["object_count"], f"object count mismatch: {pack_id}")
        for obj in manifest["objects"]:
            object_count += 1
            digest = obj["sha256"]
            asset_name = obj["asset_name"]
            require(HEX64.fullmatch(digest) is not None, f"bad object SHA: {pack_id}")
            require(asset_name.startswith(f"sha256-{digest}."), f"asset is not content-addressed: {asset_name}")
            require(int(obj["bytes"]) > 0, f"empty object: {asset_name}")
            require(bool(obj.get("release_tag")), f"missing release tag: {asset_name}")
            require(bool(obj.get("format")), f"missing object format: {asset_name}")
            unpacked_sha = obj.get("unpacked_sha256")
            unpacked_bytes = obj.get("unpacked_bytes")
            require(
                (unpacked_sha is None) == (unpacked_bytes is None),
                f"partial unpacked identity: {asset_name}",
            )
            if unpacked_sha is not None:
                require(
                    isinstance(unpacked_sha, str)
                    and HEX64.fullmatch(unpacked_sha) is not None,
                    f"bad unpacked SHA: {asset_name}",
                )
                require(
                    isinstance(unpacked_bytes, int) and unpacked_bytes > 0,
                    f"bad unpacked byte count: {asset_name}",
                )
            member_count = obj.get("member_count")
            if member_count is not None:
                require(
                    obj.get("format") == "tar.zst"
                    and isinstance(member_count, int)
                    and member_count > 0,
                    f"invalid tar member count: {asset_name}",
                )
            prior = seen_assets.get(asset_name)
            identity = (int(obj["bytes"]), digest)
            require(prior is None or prior == identity, f"conflicting object identity: {asset_name}")
            seen_assets[asset_name] = identity
            if args.assets_dir:
                local = args.assets_dir / asset_name
                require(local.is_file(), f"missing downloaded object: {local}")
                require(local.stat().st_size == int(obj["bytes"]), f"object byte mismatch: {asset_name}")
                require(sha256(local) == digest, f"object SHA mismatch: {asset_name}")
    print(f"registry valid: packs={len(seen_packs)} objects={object_count} unique_assets={len(seen_assets)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
