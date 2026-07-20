from __future__ import annotations

import hashlib
import importlib.util
import io
import tarfile
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "calculi_fetch_pack", ROOT / "scripts" / "fetch_pack.py"
)
assert SPEC is not None and SPEC.loader is not None
FETCH_PACK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FETCH_PACK)


class FetchPackTests(unittest.TestCase):
    def test_unpacked_identity_and_safe_regular_extraction(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "pack.tar"
            payload = b"sha-bound payload\n"
            with tarfile.open(archive, "w") as stream:
                directory = tarfile.TarInfo("pack/")
                directory.type = tarfile.DIRTYPE
                directory.mode = 0o755
                stream.addfile(directory)
                item = tarfile.TarInfo("pack/value.txt")
                item.size = len(payload)
                item.mode = 0o644
                stream.addfile(item, io.BytesIO(payload))

            identity = {
                "unpacked_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
                "unpacked_bytes": archive.stat().st_size,
            }
            FETCH_PACK.verify_unpacked_identity(identity, archive)
            destination = root / "extract"
            extracted = FETCH_PACK.safe_extract_tar(
                archive, destination, expected_member_count=1
            )
            self.assertEqual(extracted, destination / "pack")
            self.assertEqual((destination / "pack" / "value.txt").read_bytes(), payload)
            with self.assertRaisesRegex(SystemExit, "tar member-count mismatch"):
                FETCH_PACK.safe_extract_tar(
                    archive, root / "wrong-count", expected_member_count=2
                )

    def test_link_member_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            archive = root / "bad.tar"
            with tarfile.open(archive, "w") as stream:
                directory = tarfile.TarInfo("pack/")
                directory.type = tarfile.DIRTYPE
                stream.addfile(directory)
                item = tarfile.TarInfo("pack/link")
                item.type = tarfile.SYMTYPE
                item.linkname = "../../escape"
                stream.addfile(item)
            with self.assertRaisesRegex(SystemExit, "unsafe archive member"):
                FETCH_PACK.safe_extract_tar(archive, root / "extract")

    def test_unpacked_identity_mismatch_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            item = Path(temporary) / "value"
            item.write_bytes(b"actual")
            with self.assertRaisesRegex(SystemExit, "unpacked identity mismatch"):
                FETCH_PACK.verify_unpacked_identity(
                    {"unpacked_sha256": "0" * 64, "unpacked_bytes": 6}, item
                )


if __name__ == "__main__":
    unittest.main()
