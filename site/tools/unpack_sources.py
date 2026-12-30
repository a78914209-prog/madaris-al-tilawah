"""Restore the five versioned runtime/data files from the transfer bundle.

Normal checkouts with source files already present need no bundle. The encoded
bundle is a temporary transport workaround; prefer committing the restored
human-readable files for future edits and reviews.
"""
from pathlib import Path
import base64
import io
import zipfile

ROOT = Path(__file__).resolve().parents[2]
NAMES = ("index.html", "styles.css", "app.js", "data.json", "data.js")
TARGETS = [ROOT / "site" / name for name in NAMES]
if not all(path.is_file() for path in TARGETS):
    parts = [ROOT / "encoded" / f"bundle.part{i:02}" for i in range(1, 11)]
    if not all(part.is_file() for part in parts):
        raise SystemExit("Missing transfer bundle parts")
    data = base64.b64decode("".join(p.read_text(encoding="ascii") for p in parts), validate=True)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        expected = {"site/" + name for name in NAMES}
        if set(archive.namelist()) != expected or archive.testzip():
            raise SystemExit("Invalid transfer bundle")
        for name in NAMES:
            (ROOT / "site" / name).write_bytes(archive.read("site/" + name))
    print("Restored runtime sources from transfer bundle")
else:
    print("Runtime sources already present")
