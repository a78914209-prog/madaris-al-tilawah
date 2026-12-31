"""Regression tests for the verified release archive."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

import restore_v2_release

ROOT = Path(__file__).resolve().parents[2]


class ReleaseArchiveTests(unittest.TestCase):
    def test_release_archive_matches_every_allow_list_source(self):
        files = restore_v2_release.read_release(ROOT)
        self.assertEqual(tuple(files), restore_v2_release.FILES)
        for name, contents in files.items():
            self.assertEqual((ROOT / name).read_bytes(), contents, name)

    def test_corrupt_archive_fails_closed_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp)
            shutil.copytree(ROOT / "v2-work" / "release-transfer", clone / "v2-work" / "release-transfer")
            shutil.copytree(ROOT / "site", clone / "site")
            manifest_path = clone / "v2-work" / "release-transfer" / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["sha256"] = "0" * 64
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            before = (clone / "site/data.json").read_bytes()
            with self.assertRaisesRegex(SystemExit, "archive checksum mismatch"):
                restore_v2_release.restore_release(clone)
            self.assertEqual((clone / "site/data.json").read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
