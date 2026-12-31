"""Restore the reviewed V2 source release from checked-in text fragments.

The archive is the canonical source for the files listed below. Its manifest
contains a whole-archive checksum and per-file checksums, and is validated in
full before any tracked source is replaced.
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
PACKAGE_DIR = ROOT / "v2-work" / "release-transfer"
FILES = (
    "site/index.html",
    "site/styles.css",
    "site/app.js",
    "site/data.json",
    "site/data.js",
    "site/v2-profile.js",
    "site/v2-research.js",
    "site/README.md",
    "site/tools/build_v2.py",
    "site/tools/unpack_sources.py",
    "site/tools/validate_data.py",
    "site/tools/data.schema.json",
    "site/tools/restore_v2_release.py",
    "site/tools/test_build_v2.py",
    "site/tools/test_unpack_sources.py",
    "site/tools/test_validate_data.py",
    "site/tools/test_restore_v2_release.py",
)
MAX_ARCHIVE_BYTES = 20 * 1024 * 1024
MAX_MEMBER_BYTES = 5 * 1024 * 1024


def read_release(root: Path | str = ROOT) -> dict[str, bytes]:
    """Decode and fully validate the release without writing any files."""
    root = Path(root).resolve()
    folder = root / "v2-work" / "release-transfer"
    try:
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        if manifest.get("format") != 1:
            raise ValueError("unsupported manifest format")
        part_count = manifest.get("part_count")
        if not isinstance(part_count, int) or not 1 <= part_count <= 100:
            raise ValueError("invalid part_count")
        if manifest.get("files") != list(FILES):
            raise ValueError("manifest file inventory does not match the allow-list")
        encoded = "".join(
            (folder / f"part-{index:03}").read_text(encoding="ascii")
            for index in range(part_count)
        )
        payload = base64.b64decode(encoded, validate=True)
    except (OSError, UnicodeError, json.JSONDecodeError, binascii.Error, TypeError) as exc:
        raise SystemExit(f"Invalid V2 release package: {exc}") from exc
    except ValueError as exc:
        raise SystemExit(f"Invalid V2 release package: {exc}") from exc

    if len(payload) > MAX_ARCHIVE_BYTES:
        raise SystemExit("Invalid V2 release package: archive exceeds size limit")
    if hashlib.sha256(payload).hexdigest() != manifest.get("sha256"):
        raise SystemExit("Invalid V2 release package: archive checksum mismatch")
    expected_hashes = manifest.get("file_sha256")
    if not isinstance(expected_hashes, dict) or set(expected_hashes) != set(FILES):
        raise SystemExit("Invalid V2 release package: invalid per-file checksum inventory")

    try:
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            infos = archive.infolist()
            names = [info.filename for info in infos]
            if len(names) != len(FILES) or set(names) != set(FILES):
                raise SystemExit("Invalid V2 release package: unexpected archive members")
            for info in infos:
                mode = info.external_attr >> 16
                kind = stat.S_IFMT(mode)
                if info.is_dir() or kind not in (0, stat.S_IFREG):
                    raise SystemExit("Invalid V2 release package: non-regular member")
                if info.file_size > MAX_MEMBER_BYTES:
                    raise SystemExit("Invalid V2 release package: member exceeds size limit")
            bad_member = archive.testzip()
            if bad_member is not None:
                raise SystemExit(f"Invalid V2 release package: CRC failure in {bad_member}")
            files = {name: archive.read(name) for name in FILES}
    except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
        raise SystemExit(f"Invalid V2 release package: {exc}") from exc

    for name, contents in files.items():
        if hashlib.sha256(contents).hexdigest() != expected_hashes[name]:
            raise SystemExit(f"Invalid V2 release package: file checksum mismatch for {name}")
    return files


def restore_release(root: Path | str = ROOT) -> None:
    """Validate then atomically replace each file from the canonical release."""
    root = Path(root).resolve()
    files = read_release(root)
    staged: list[tuple[Path, Path]] = []
    try:
        for name, contents in files.items():
            target = root / name
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise SystemExit(f"Refusing non-regular release target: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            fd, temp_name = tempfile.mkstemp(prefix=f".{target.name}.", dir=target.parent)
            temp_path = Path(temp_name)
            with os.fdopen(fd, "wb") as stream:
                stream.write(contents)
                stream.flush()
                os.fsync(stream.fileno())
            staged.append((temp_path, target))
        for temp_path, target in staged:
            os.replace(temp_path, target)
    except OSError as exc:
        raise SystemExit(f"Could not restore V2 release: {exc}") from exc
    finally:
        for temp_path, _target in staged:
            try:
                temp_path.unlink(missing_ok=True)
            except OSError:
                pass
    print("V2 release archive checksums verified and sources restored")


if __name__ == "__main__":
    restore_release()
