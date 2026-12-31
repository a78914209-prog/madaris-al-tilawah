#!/usr/bin/env python3
"""Add a versioned visual-only stylesheet to every built route."""
from pathlib import Path
import os
import shutil

root = Path(__file__).resolve().parents[2]
built = root / '_site'
source = root / 'site' / 'visual-refinement.css'
if not built.is_dir() or not source.is_file():
    raise SystemExit('Built site or visual stylesheet missing')
shutil.copyfile(source, built / 'visual-refinement.css')
pages = list(built.rglob('*.html'))
if not pages:
    raise SystemExit('No built HTML pages found')
for page in pages:
    content = page.read_text(encoding='utf-8')
    if content.count('</head>') != 1:
        raise SystemExit(f'Unexpected head: {page}')
    relative = os.path.relpath(built / 'visual-refinement.css', page.parent).replace(os.sep, '/')
    tag = f'<link rel="stylesheet" href="{relative}">\n'
    if 'visual-refinement.css' not in content:
        page.write_text(content.replace('</head>', tag + '</head>'), encoding='utf-8')
print(f'Applied visual refinement to {len(pages)} pages')
