# مدارس التلاوة | Madaris Al-Tilawah

A developing, sourced encyclopedia of Quran reciters. All 96 original roster rows are preserved; research is ongoing. Rows 43 and 81 are linked as the same person, not presented as two confirmed distinct people.

The site interface, research tools and documentation are under `site/`; the GitHub Pages workflow is under `.github/workflows/`.

## Verified source package

The complete V2 release is checked in as a checksum-verified archive in `v2-work/release-transfer/`. The Pages workflow restores its exact allow-listed files with `python site/tools/restore_v2_release.py` before validation and deployment. The smaller `encoded/bundle.part*` package is a fallback containing only the seven browser runtime files; restore it locally only when those files are absent with `python site/tools/unpack_sources.py`. Both packages are plain Base64 transport fragments, not encryption. Never put secrets in this public repository.

Sources exist for some claims, but inclusion of a citation is not a guarantee of correctness, and most entries await further research. Audio rights require separate verification.
