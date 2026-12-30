# مدارس التلاوة | Madaris Al-Tilawah

A developing, sourced encyclopedia of Quran reciters. All 96 original roster rows are preserved; research is ongoing. Rows 43 and 81 are linked as the same person, not presented as two confirmed distinct people.

The site interface, research tools and documentation are under `site/`; the GitHub Pages workflow is under `.github/workflows/`.

## Temporary source-transfer workaround

A file-transfer limitation required bundling the five runtime/data files as six `encoded/bundle.part*` text fragments. They are not encryption. The workflow reconstructs the exact files before validation and deployment. To restore them locally, run `python site/tools/unpack_sources.py`. For normal editing and code review, restore and commit the human-readable files, then remove the fragments once they are no longer needed. Never put secrets in this public repository.

Sources exist for some claims, but inclusion of a citation is not a guarantee of correctness, and most entries await further research. Audio rights require separate verification.
