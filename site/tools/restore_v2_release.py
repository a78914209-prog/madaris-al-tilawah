from pathlib import Path
import base64, io, zipfile, hashlib
ROOT = Path(__file__).resolve().parents[2]
PARTS = 34
SHA256 = 'da4f988f14fd2f796078430e5b2e8e28f899d4c0d6edf2ceff0517ad0895619d'
OVERLAY_SHA256 = 'e966f722b1853e1a107358c0def6306911bca29b7be4723689b28ad473564f97'
FINAL_CSS_SHA256 = 'd783cd7791d25fca5db27b04c0472cb5cf2af4e6b2a986b21e61abc6fd70ba02'
EXPECTED = set(['site/index.html', 'site/styles.css', 'site/app.js', 'site/data.json', 'site/data.js', 'site/v2-profile.js', 'site/v2-research.js', 'site/tools/build_v2.py', 'site/tools/unpack_sources.py', 'site/tools/validate_data.py', 'site/tools/data.schema.json', 'site/tools/test_build_v2.py', 'site/tools/test_unpack_sources.py', 'site/tools/test_validate_data.py'])
folder = ROOT / "v2-work" / "release-transfer"
raw = base64.b64decode("".join((folder / f"part-{i:03}").read_text(encoding="ascii") for i in range(PARTS)), validate=True)
if hashlib.sha256(raw).hexdigest() != SHA256:
    raise SystemExit("Transfer package checksum mismatch")
overlay = (folder / "visual-overlay.css").read_bytes() + (folder / "visual-overlay-2.css").read_bytes()
if hashlib.sha256(overlay).hexdigest() != OVERLAY_SHA256:
    raise SystemExit("CSS overlay checksum mismatch")
with zipfile.ZipFile(io.BytesIO(raw)) as archive:
    members = archive.infolist()
    if len(members) != len(EXPECTED) or {x.filename for x in members} != EXPECTED or archive.testzip() is not None:
        raise SystemExit("Unexpected or invalid V2 archive members")
    if any(x.file_size > 5_000_000 for x in members):
        raise SystemExit("V2 archive member exceeds limit")
    data = {x.filename: archive.read(x) for x in members}
# Remove the requested verification badges without changing claims or sources.
app_old = b'function status(r){return `<span class="badge${hasCited(r)?" badge-evidence":" badge-pending"}">${e(M.t(hasCited(r)?"statusCited":"statusPending"))}</span>`;}'
app_new = b'function status(r){return hasCited(r) ? "" : `<span class="badge badge-pending">${e(M.t("statusPending"))}</span>`;}'
profile_old = b''' + '</p><span class="badge">' + e(hasLinkedSource ? label("cited") : label("uncited")) + "</span>" + refs'''
profile_new = b''' + '</p>' + (hasLinkedSource ? "" : '<span class="badge">' + e(label("uncited")) + '</span>') + refs'''
for filename, old, new in (("site/app.js", app_old, app_new), ("site/v2-profile.js", profile_old, profile_new)):
    if data[filename].count(old) != 1:
        raise SystemExit(f"Expected badge template not found exactly once: {filename}")
    data[filename] = data[filename].replace(old, new, 1)

# Restore reviewed presentation scripts; the research dataset is not modified.
import json, zlib
presentation_raw = b"".join((folder / f"presentation-bundle-{i:02}.b64").read_bytes() for i in range(4))
if hashlib.sha256(presentation_raw).hexdigest() != '5f306eeef0c937892cfd860b469f7fc8bbfde51d9384241a94cd152d9ae49c34':
    raise SystemExit("Presentation bundle checksum mismatch")
presentation = json.loads(zlib.decompress(base64.b64decode(presentation_raw, validate=True)))
expected_presentation = {"site/app.js", "site/v2-profile.js", "site/tools/build_v2.py", "site/tools/test_build_v2.py"}
if set(presentation) != expected_presentation:
    raise SystemExit("Unexpected presentation bundle members")
for target, text in presentation.items():
    if not isinstance(text, str) or len(text) > 1_000_000:
        raise SystemExit(f"Invalid presentation file: {target}")
    data[target] = text.encode("utf-8")

data["site/styles.css"] += overlay
if hashlib.sha256(data["site/styles.css"]).hexdigest() != FINAL_CSS_SHA256:
    raise SystemExit("Final stylesheet checksum mismatch")
for name, contents in data.items():
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(contents)
print("V2 package integrity verified and restored")
