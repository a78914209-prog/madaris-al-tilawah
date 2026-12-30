# Research batch 3 — notes

- Scope: empty records 65–96; preserved master `site/data.json` and `site/data.js`. Existing index 89 was not included because it already has a claim; indices 43/81 were not merged or changed.
- Added 9 evidence-backed records: 67, 71, 73, 79, 85, 88, 90, 95, 96. The other 22 previously empty rows are intentionally omitted: searches did not yield a strong enough exact-identity match or reliable direct evidence.
- 16 unique source IDs (`b3-` prefix); every source URL included in the JSON was opened with web extract. Each claim only references source IDs in its own record.
- Scope cautions: index 67 has only a specialist audio-catalog listing, explicitly not a full biography. Index 85 rests on one newspaper family-history report. Index 95 is a newspaper review of a book, not primary documentation.
- Discrepancies flagged in claims: index 71 sources disagree on birth day (1 vs 3 November 1937); index 90 sources give different expanded forms of the name. For index 96, a search-result snippet from a syndicated item appeared to give 1964, conflicting with Al-Ittihad's 1960, but its page could not be extracted (404); it is excluded from the JSON and should not be treated as verified.
- Identity safeguards: omitted near-matches where the roster name differs materially from the source name (including the suspected Shahat al-Hilali / Shahat al-Hilay variation, the al-Tantawi name variants, and Hajjaj / Abu al-Hajjaj variants); did not merge any rows or infer nationality from audio catalogs.


## Independent source audit (2026-12-30)

- Re-opened all 16 cited direct pages and checked each claim against the page text and `site/data.json` roster identity. JSON parses; 9 records / 14 claims / 16 sources; all references resolve, and no source is unused.
- Retained all 14 claims; rejected 0 and removed 0 records. Sources support the claims as stated, including the bounded catalog-only phrasing for index 67 and interview attribution for index 73. Corrected a Persian-script spelling of «المصری الیوم» in index 71; no factual wording change was needed.
- Preserved unresolved source differences: index 71 gives 1 versus 3 November 1937; index 90 gives two expanded name forms. Index 85 and 95 remain single-secondary-source claims (Masrawy); index 95's statements are properly attributed to the essay rather than asserted as independently verified facts.
- Index 96 source check: Al-Ittihad supports birth date/place and ten years at Fath Mosque; Al-Araby al-Jadeed supports the appointment as a major breakthrough; Veto (2019/2025) supports the radio/TV and UAE-role descriptions. No unrelated claims were added.
