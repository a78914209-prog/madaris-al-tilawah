#!/usr/bin/env python3
"""Rebuild the checksum-verified V2 release-transfer package from its allow-list."""
from __future__ import annotations

import base64
import hashlib
import io
import json
from pathlib import Path
import zipfile

from restore_v2_release import FILES, PACKAGE_DIR, ROOT

PART_SIZE = 6000


def package() -> None:
    files = {name: (ROOT / name).read_bytes() for name in FILES}
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in FILES:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            archive.writestr(info, files[name], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    payload = stream.getvalue()
    encoded = base64.b64encode(payload).decode("ascii")
    parts = [encoded[start:start + PART_SIZE] for start in range(0, len(encoded), PART_SIZE)]
    PACKAGE_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {
        "format": 1,
        "part_count": len(parts),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "files": list(FILES),
        "file_sha256": {name: hashlib.sha256(files[name]).hexdigest() for name in FILES},
    }
    (PACKAGE_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for index, part in enumerate(parts):
        (PACKAGE_DIR / f"part-{index:03}").write_text(part, encoding="ascii")
    for stale in PACKAGE_DIR.glob("part-*"):
        if stale.name[5:].isdigit() and int(stale.name[5:]) >= len(parts):
            stale.unlink()
    print(f"Packaged {len(FILES)} allow-listed files into {len(parts)} verified fragments ({len(payload)} archive bytes).")


if __name__ == "__main__":
    package()
