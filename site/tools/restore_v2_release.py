from pathlib import Path
import base64, io, zipfile, hashlib
ROOT = Path(__file__).resolve().parents[2]
PARTS = 34
SHA256 = 'da4f988f14fd2f796078430e5b2e8e28f899d4c0d6edf2ceff0517ad0895619d'
OVERLAY_SHA256 = '509b8c26a36b38aa8118270d00ea26bd14340cd92b53fbe89008db016ad31ca2'
FINAL_CSS_SHA256 = 'd29e2aafe706dbe3deaa35ed74bc46e981239413121801f7e6136878d581e673'
EXPECTED = set(['site/index.html', 'site/styles.css', 'site/app.js', 'site/data.json', 'site/data.js', 'site/v2-profile.js', 'site/v2-research.js', 'site/tools/build_v2.py', 'site/tools/unpack_sources.py', 'site/tools/validate_data.py', 'site/tools/data.schema.json', 'site/tools/test_build_v2.py', 'site/tools/test_unpack_sources.py', 'site/tools/test_validate_data.py'])
folder = ROOT / "v2-work" / "release-transfer"
raw = base64.b64decode("".join((folder / f"part-{i:03}").read_text(encoding="ascii") for i in range(PARTS)), validate=True)
if hashlib.sha256(raw).hexdigest() != SHA256:
    raise SystemExit("Transfer package checksum mismatch")
overlay = (folder / "visual-overlay.css").read_bytes()
if hashlib.sha256(overlay).hexdigest() != OVERLAY_SHA256:
    raise SystemExit("CSS overlay checksum mismatch")
with zipfile.ZipFile(io.BytesIO(raw)) as archive:
    members = archive.infolist()
    if len(members) != len(EXPECTED) or {x.filename for x in members} != EXPECTED or archive.testzip() is not None:
        raise SystemExit("Unexpected or invalid V2 archive members")
    if any(x.file_size > 5_000_000 for x in members):
        raise SystemExit("V2 archive member exceeds limit")
    data = {x.filename: archive.read(x) for x in members}
data["site/styles.css"] += overlay
if hashlib.sha256(data["site/styles.css"]).hexdigest() != FINAL_CSS_SHA256:
    raise SystemExit("Final stylesheet checksum mismatch")
for name, contents in data.items():
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(contents)
print("V2 package integrity verified and restored")
