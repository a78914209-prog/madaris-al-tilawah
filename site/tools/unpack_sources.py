"""Restore the complete V2 runtime set from the temporary transfer bundle.

A checkout either has all seven runtime files or none. The bundle is only a
transport fallback: it is validated in full before any destination is created,
and existing source files are never overwritten.
"""
from __future__ import annotations

import base64
import binascii
import io
import os
from pathlib import Path
import stat
import zipfile

ROOT = Path(__file__).resolve().parents[2]
NAMES = (
    "index.html",
    "styles.css",
    "app.js",
    "data.json",
    "data.js",
    "v2-profile.js",
    "v2-research.js",
)
EXPECTED_MEMBERS = frozenset("site/" + name for name in NAMES)
PART_NAMES = tuple(f"bundle.part{i:02}" for i in range(1, 35))
MAX_BUNDLE_BYTES = 10 * 1024 * 1024


def _bundle_files(root: Path) -> dict[str, bytes]:
    parts = [root / "encoded" / name for name in PART_NAMES]
    if not all(part.is_file() for part in parts):
        missing = [part.name for part in parts if not part.is_file()]
        raise SystemExit("Missing transfer bundle parts: " + ", ".join(missing))
    try:
        encoded = "".join(part.read_text(encoding="ascii") for part in parts)
        payload = base64.b64decode(encoded, validate=True)
    except (OSError, UnicodeError, binascii.Error) as exc:
        raise SystemExit(f"Invalid transfer bundle encoding: {exc}") from exc

    if len(payload) > MAX_BUNDLE_BYTES:
        raise SystemExit("Invalid transfer bundle: archive exceeds size limit")
    try:
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            infos = archive.infolist()
            names = [info.filename for info in infos]
            if len(names) != len(EXPECTED_MEMBERS) or set(names) != EXPECTED_MEMBERS:
                raise SystemExit("Invalid transfer bundle: expected exactly the seven V2 runtime files")
            for info in infos:
                # Exact member names already prevent traversal; reject links and
                # directory entries as well so extraction can only create files.
                mode = info.external_attr >> 16
                kind = stat.S_IFMT(mode)
                if info.is_dir() or (kind not in (0, stat.S_IFREG)):
                    raise SystemExit("Invalid transfer bundle: non-regular archive member")
            bad_member = archive.testzip()
            if bad_member is not None:
                raise SystemExit(f"Invalid transfer bundle: CRC failure in {bad_member}")
            files = {name: archive.read("site/" + name) for name in NAMES}
    except Exception as exc:
        raise SystemExit(f"Invalid transfer bundle: {exc}") from exc
    return files


def restore_sources(root: Path | str = ROOT) -> bool:
    """Restore files when all are absent; return False when already complete."""
    root = Path(root).resolve()
    targets = [root / "site" / name for name in NAMES]
    present = [path.exists() for path in targets]
    if all(present):
        print("All seven V2 runtime sources already present; left unchanged")
        return False
    if any(present):
        existing = [path.name for path, exists in zip(targets, present) if exists]
        missing = [path.name for path, exists in zip(targets, present) if not exists]
        raise SystemExit(
            "Partial V2 runtime checkout; refusing to overwrite or mix files "
            f"(present: {', '.join(existing)}; missing: {', '.join(missing)})"
        )

    files = _bundle_files(root)  # Validate/decode everything before writing.
    site_dir = root / "site"
    if not site_dir.is_dir():
        raise SystemExit(f"Missing site directory: {site_dir}")

    created: list[Path] = []
    try:
        # Exclusive creation ensures a concurrent/pre-existing file is never
        # silently replaced. Roll back only files created by this invocation.
        for name in NAMES:
            target = site_dir / name
            fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
            created.append(target)
            with os.fdopen(fd, "wb") as stream:
                stream.write(files[name])
    except OSError as exc:
        for target in created:
            try:
                target.unlink()
            except OSError:
                pass
        raise SystemExit(f"Could not restore complete V2 runtime set: {exc}") from exc
    print("Restored all seven V2 runtime sources from transfer bundle")
    return True


def main() -> int:
    restore_sources()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
