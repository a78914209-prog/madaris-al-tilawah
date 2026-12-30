# Research batch 5 — roster indices 51–96

## Outcome and scope

- Reviewed the still-empty records in `site/data.json` for indices 51–96. Added only entries with a direct source and sufficiently exact name/identity linkage.
- **10 records survived audit** (indices **52, 56, 57, 61, 62, 63, 66, 69, 91, 94**), with **10 multilingual claims and 11 cited source records**. Eleven candidate records were rechecked; index 78 was rejected for unresolved name mismatch.
- **22 of the 32 previously empty records remain unfilled**: 58, 59, 60, 64, 65, 68, 70, 72, 74, 75, 76, 77, 78, 80, 81, 82, 83, 84, 86, 87, 92, 93. No identity merges or speculative claims were made.
- Existing sourced records were not repeated. `site/data.json` and other shared master/site files were not modified.

## Added evidence and boundaries

- **52 — Muhammad Ahmad Basyuni:** Islamweb Audio directly labels the exact-name page as a reciter page and shows 11 audio items. Claim is catalog-only.
- **56 — Mansur al-Shami al-Damanhuri:** Egypt's Ministry of Awqaf directly names him as a prominent Egyptian reciter and gives the fuller form Muhammad Mansur Mahmud al-Shami.
- **57 — Muhammad Farid al-Sindiyuni:** the Ministry of Awqaf explicitly links the radio name to Abd al-Azim Hassan al-Sumni and describes him as a notable Egyptian recitation voice. A less reliable legacy blog gives a different birth year (1912, with 1913 also mentioned), while the Ministry page says 1916; no birth-date claim was added.
- **61 — Hassan al-Manakhli:** Tilawah Network lists an exact-name reciter page and one recording attributed to his voice. Claim is limited to that index/recording; its biographical blurb was not used.
- **62 — Saeed Muhammad Nur:** Midad explicitly calls him a Sudanese Qur'an reciter from Jazirat Bana; Islamweb Audio has a reciter page under the same name. Neither source's full biographical narrative was reproduced. The visible item counts differ between pages, so no count is asserted.
- **63 — Muhammad Hamid al-Salkawi:** Masrawy directly describes him as a known Qur'an reciter approved by radio and television; wording is attributed to the 2024 report.
- **66 — Ahmed Shahat Lasheen:** the video title/description and spoken introduction name Ahmed Shahat Lasheen (أحمد شحات لاشين) and identify him as a reciter at Jamia Masjid Al-Fateh. The title/description label the event 30 April 2012; the source’s own upload date is 5 October 2026. These are kept distinct; claim supports only this recorded appearance, not a broader biography or identity beyond the exact-name attribution.
- **69 — Taha Abdelwahab:** IQNA's headline uses the roster's short form and the article uses the expanded form Taha Muhammad Abdelwahab, describing him as an Egyptian reciter and Qur'anic vocal-performance/maqamat expert.
- **91 — Abdullah Hassan Omran:** Al-Gomhuria Online identifies him as a radio Qur'an reciter and reports joining radio in 1998.
- **94 — Abd al-Jalil al-Banna:** the Abd al-Azim Shrine Qur'an Education Center puts the exact-name page in its “Egyptian reciters” category. Claim is limited to that institutional catalog placement.

## Unfilled names and reasons

- **58 Ahmed al-Asfouri:** search results included generic/shorter Asfur variants and low-context reposts; no sufficiently exact, reliable identity link.
- **59 Shaban al-Hamdawi:** results were unrelated Hamdawi names/recordings, not a dependable exact match.
- **60 Ahmad al-Shinawi:** multiple unrelated bearers and low-context recording reposts; no disambiguator matching this roster row.
- **64 Ahmad Zaki Radi:** results chiefly concern **Abd al-Wahid Zaki Radi**, a different, longer name; not merged.
- **65 Shahat al-Hilay:** variants resembling al-Hilali/al-Hilay remain unresolved; no verified identity equivalence.
- **68 Yahya Sharqawi:** a result using the expanded name Muhammad Yahya al-Sharqawi was not independently linked to the roster's shorter name.
- **70 Hamad Muhammad Imam Hussein:** indexed material generally names Muhammad Imam Hussein without the roster's first component; no exact linkage.
- **72 Mahmoud Ali al-Faraj:** sources surfaced **Ali Mahmoud Faraj**, with the personal-name order reversed; not treated as the same person.
- **74 Taha al-Mustafa:** similar/expanded forms found in recitation searches did not directly identify this roster entry.
- **75 Mahmoud Saber:** Youm7 has a profile of a reciter with this common name from Sharqia, but the roster supplies no unique detail tying it to that person; deliberately not merged.
- **76–77 Abd al-Wahhab al-Tantawi / Ismail al-Tantawi:** possible al-Tantawi name forms did not reliably discriminate these two separate roster entries; no cross-row merge.
- **78 — Abd al-Aziz Ali al-Faraj:** Al-Wafd’s direct article names عبد العزيز علي فرج (Farag), while the roster has عبدالعزيز علي الفرج (al-Faraj). The shared core is not enough to establish that the extra definite article is merely orthographic; removed the claim and source rather than infer identity.
- **80 Hajjaj Abu al-Mana'i:** surfaced material named Mahmoud Abu al-Hajjaj al-Mana'i, a materially different form; rejected as an identity guess.
- **81 Muhammad al-Sayfi:** a similar name elsewhere in the catalog is not grounds to merge records; this row remains untouched.
- **82 Abd al-Karim al-Qaitani:** variant spellings in results could not be shown to identify this exact person.
- **83 Abd al-Maqsud al-Manufi:** no reliable direct exact-name source surfaced; low-quality aggregations and unrelated Abd al-Maqsud names were excluded.
- **84 Abu al-Aynayn Muhammad Ghalloush:** results predominantly referred to the distinct famous reciter Abu al-Aynayn Shuaisha; no identity conflation.
- **86 Muhammad Salim Hamada al-Minshawi:** the exact-name result reviewed concerned a Qur'an teacher/catalog profile, not evidence that this roster entry is a reciter.
- **87 Sayyid Tayib al-Minshawi:** sources mention Tayib al-Minshawi in family/relative contexts; they do not establish an independently identified reciter matching the roster row.
- **92 Ahmad Shaaban:** search results surfaced several different Ahmad Shaabans, including expanded-name forms; no unique match.
- **93 Abu al-Wafa Saeedi:** results include Mahmoud and Muhammad Abu al-Wafa al-Saidi; the shortened roster name does not identify which person, so no merge.

## Audit

- Reopened all 12 candidate source pages directly and checked each retained claim against its source and all three translations. The index-78 source was removed with its claim; all 11 surviving source IDs are unique, used, and resolve locally.
- Rechecked source-specific publication dates against the pages: for index 66 the 2012 date is the event label, while 2026-10-05 is the video upload date; for the news pages the stored source date is the article date, not the historical event date mentioned in the claim.
- Parsed the JSON and checked the batch schema against `research-batch-3.json`; the audited file has 10 records, 10 claims, and 11 sources.
- Direct specialist catalogs were used only for the exact page/listing/audio facts they display. News reports and institutional profiles are described as their own reporting rather than framed as independent consensus.
- Batch artifact: `research-batch-5.json`.
