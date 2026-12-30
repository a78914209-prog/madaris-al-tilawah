# Research batch 2 — notes

- Scope: initially empty records in `site/data.json`, indices 33–64. Master `data.json` and `data.js` were not modified.
- Result: 14 records researched (indices 33, 35, 36, 38, 41–45, 49, 51, 53–55), 22 claims, and 15 unique source records. Every included source URL was checked with web extract; sources are linked to claims using unique `b2-` IDs.
- Index 41: kept the birth-year/place discrepancy explicit (Al-Wafd reports al-Baghalah/1852; Al-Ain reports al-Abbasiyah/circa 1865). No resolution claimed.
- Index 43 remains its own record as instructed; it was not merged with index 81, and the master dataset was left untouched.
- Coverage is intentionally selective: these are supported facts, not complete biographies. Several entries rely on institutional or press biographies rather than primary archival documentation; each source entry notes that limitation.
- Left unfilled among the initially empty target records: 37, 39, 40, 46–48, 50, 52, 56–64. Research yielded no sufficiently strong, direct, identity-secure source set for these within scope. In particular, 46's strongest leads treated al-Naqshabandi chiefly as a religious chanter (not enough for a reciter profile); 56 was not matched to the distinct “Mansour Shami Damanhuri” record, avoiding conflation with Mansour Baddar (44); and several names had ambiguous identity or only thin/weak biographical snippets. Index 34 already had claims and was not changed.
- One candidate page for Hassan al-Manakhli (index 61) was accessible only from cached extract (live fetch returned HTTP 403) and relied on a book retelling; it was not included.


## Critical source audit (2026-12-30)

- Re-opened all 15 cited direct source pages with web extract and matched the biographies to the original roster names in `site/data.json`. Outcome: 22/22 claims retained (0 rejected); all 14 populated entries are roster-matched. The 15 source records are all used by claims; no empty entries or unused references remain.
- Corrected index 33 in all three languages: the interview says al-Sharqawi appeared before the reciters' examination committee and became approved in 2010; it does not explicitly say he “passed” the test. Wording now reports appearance before the committee and subsequent approval, without asserting a pass.
- Corrected index 45 in all three languages: removed “about age eleven.” The cited page says he became a reciter in 1910 and separately gives 1899 as his birth year; the age was an inferred calculation, not a directly stated fact. The 1910 claim remains.
- Index 41's birthplace/birth-year conflict is genuinely present in the two pages checked (Al-Wafd: al-Baghalah/1852; Al-Ain: al-Abbasiyah/circa 1865); retained as disputed, without selecting a version. No other conflicting factual details were asserted by the audited claims.
- Remaining claims were supported by the text of their cited pages, and their Persian/Arabic/English versions were checked for equivalent scope. Caveat: most biographies are secondary press or institutional profiles rather than primary records; the entries attribute claims accordingly. Index 53's memorization age is relayed by the news story from the TV program report, not independently documented.
