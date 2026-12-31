پژوهش برای پرونده‌های خالی — ۳۱ دسامبر ۲۰۲۶

برای ۲۴ ردیف بدون ادعا جست‌وجو شد. پنج ردیف ۳۲، ۷۷، ۸۱، ۸۶، ۸۷ با ادعاهای محدود و بعد از بازبینی مستقل تکمیل شدند. دیگر پرونده‌ها به دلیل نبود شواهد کافی بدون ادعا ماندند. این به معنی تکمیل زندگی‌نامه‌ها نیست.

# Independent audit — research-final candidates

Scope: five candidates (#32, #77, #81, #86, #87) in `research-final-a.json`, `research-final-b.json`, and `research-final-c.json`. Checked the original roster names in `site/data.json` against the directly read source pages and compared each Persian, Arabic, and English claim. Candidate JSON files only were edited; no master data was changed.

## Decisions

- **#32 — accept after narrowing.** Roster: `احمد عبد السلام هیبة`; source page heading: `أحمد عبدالسلام هيبة` (spacing/script variation, same full name). The Tilawah Network page lists one entry, `يس والضحى والشرح`, beneath that profile. The page does not independently establish who is heard in the recording. Revised all three languages to claim only the catalog entry and explicitly avoid asserting voice identity. No recording-rights claim is made. [Source](https://tilawah.net/authors/ahmd-aabdalslam-hyb). Page has no publication date; `date: null` is appropriate; access date remains 2026-12-31.
- **#77 — accept, catalog-only.** Roster `اسماعیل الطنطاوی` matches source heading `اسماعيل الطنطاوي`. The page explicitly displays **7** recitations under that profile. The wording stays limited to the site's catalog listing/attribution; it does not claim independent identity verification or recording rights. [Source](https://tilawah.net/authors/asmaaayl-altntaoy). No publication date is shown; `date: null` is appropriate; access date remains 2026-12-31.
- **#81 — accept.** Roster has `محمد الصیفی`; per the supplied user-established equality, this is the same candidate as the source's full `محمد محمد الصيفي`. The Egyptian Ministry of Awqaf page calls him a Qur'an reciter and says he was among the first generation approved at Egyptian Radio. All language versions are supported; English was tightened to match the source's “first generation” phrasing. [Source](https://awkafonline.gov.eg/content-sections/131/11140/الشيخ-محمد-الصيفي-الملقب-بأبي-القراء). Metadata date **2026-07-05** matches the date printed on the page; access date 2026-12-31.
- **#86 — accept, with identity checked against the full name.** Roster `محمد سلیم حماده المنشاوی` matches the source's `محمد سليم حمادة المنشاوي`. The Midad article says he came from al-Munsha'ah to teach Qur'an to Asfun and neighboring villages, and expressly says he memorized the Qur'an in the seven readings. Thus the teacher/memorizer claims are supported. [Source](https://midad.com/index.php/article/204129/الشيخ-البطيخي-معلم-عبد-الباسط-والمنشاوي). The article itself displays **08-11-2007** (also 27 Shawwal 1428), matching metadata; access date 2026-12-31.
- **#87 — accept, with father/son distinction preserved.** Roster `سید تایب المنشاوی` matches the source's `السيد تايب المنشاوي`. The Al-Wafd article explicitly says Sayyid Tayib was the father of Siddiq and separately describes Siddiq as one of Egypt's early reciters. The three-language claim correctly assigns “early reciter” to Siddiq, not to roster candidate Sayyid Tayib. [Source](https://www.alwafd.news/5949118). Metadata date **2026-09-01** matches the date printed on the page; access date 2026-12-31.

## False-match / uncertainty notes

- **No false match found** among the five. #32 and #77 are roster-to-site-profile matches only, not independently verified voice identities. #86's exact multi-part name and teacher context disambiguate it from other Minshawi-family names. #87's source discusses father and son together; the claim keeps them distinct and does not transfer the son's reciter description to the father.
- The source pages themselves remain the evidence: the catalog sources at #32/#77 only establish catalog contents, and the biographical statements at #86/#87 are those sources' own reports, not independent corroboration.

## Files changed

- `research-final-a.json` — narrowed #32 in Persian, Arabic, and English.
- `research-final-c.json` — aligned #81 English wording with the source.
- `research-final-b.json` — no changes; #77 accepted as written.


## پرونده‌های باقی‌مانده
Research batch A (final): only index 32 was sufficiently identified and directly supported. No other rows were added.

Unresolved / omitted:
- 40 — An Egyptian State Information Service result for Yusuf Khafaji al-Minilawi was found, but direct page extraction returned HTTP 404. The result describes him primarily as a singer/munshid; not enough verified, directly opened evidence for this reciter record.
- 58 — “Ahmed al-Asfour” is not distinctive enough to identify the intended person; a direct recording page uses the same short name but does not disambiguate identity.
- 59 — No reliable, direct source for the exact name “Shaban al-Hamdawi” was found; results were unrelated or only weak name matches.
- 60 — “Ahmed al-Shinawi” is ambiguous; surfaced sources referred to other historical people and did not establish this reciter’s identity.
- 64 — Search results for “Abd al-Wahid Zaki Radi” do not match the recorded name “Ahmed Zaki Radi”; no identity inference made.
- 65 — Direct Islamweb audio catalog names “Shahata al-Hilali,” while the row’s recorded form is “Shahata al-Hilay”; the spelling/identity mapping was not established, so omitted.
- 68 — Direct recording results name “Muhammad Yahya al-Sharqawi”; the row contains only “Yahya Sharqawi,” and the identity link was not established.

No changes were made to data.json or other shared project files.

# Audit notes — final batch B (31 December 2026)

- Only index 77 yielded a defensible, directly opened source: Tilawah's profile explicitly names إسماعيل الطنطاوي and catalogs seven recitations. The claim is limited to that site's attribution; the page's brief birthplace/year snippet was not added as a biographical fact.
- Index 70 unresolved: search results surfaced محمد الإمام حسين (including a death notice and a recitation listing), not the row's full name حمد محمد امام حسین. No identity equivalence assumed.
- Index 72 unresolved: the directly opened Egyptian Ministry of Awqaf profile is for الشيخ علي محمود فرج, with the order علی محمود; the row says محمود علی الفرج. Did not silently normalize the potentially material name difference. Reviewed: https://awkafonline.gov.eg/content-sections/131/11216/الشيخ-علي-محمود-فرج-محطات-في-حياة-صاحب-الصوت-العذب
- Index 74 unresolved: exact-name searches for طه المصطفى did not yield a reliable, directly identifying profile; results were unrelated or bore different/expanded names.
- Index 75 unresolved: search found a regional-news profile titled «القارئ محمود صابر» (https://voiceofbeladynews.com/investigations/2091727.html), but direct page extraction failed with HTTP 504 and no cached text was available. No unsupported biography/catalog attribution retained.
- Index 76 unresolved: results chiefly identify محمد عبد الوهاب الطنطاوي as a reciter, not the row's shorter عبدالوهّاب الطنطاوي as an independently established same individual. No merge based on a shared name element.
- Index 78 unresolved by design: the row is عبدالعزيز علی الفرج; directly opened Al-Wafd page names عبد العزيز علي فرج (without ال in فرج). Given the explicit ambiguity caution, similarity alone is insufficient to attach that biography. Reviewed: https://www.alwafd.news/5795608
- Index 80 unresolved: results identify محمود أبو الحجاج المناعي, while the row is حجاج ابوالمناعی. Name-form mismatch; no identity match inferred from search snippets.
- No master data or shared project file changed. Finding JSON contains only index 77.

Unresolved target rows (left out of research-final-c.json):
- 82 عبدالکریم القیطانی: searches returned unrelated/near-name الغيطاني results; no direct reliable identification for the exact name.
- 83 عبدالمقصود المنوفي: only a low-quality user-uploaded recitation result surfaced; insufficient to establish the person.
- 84 ابوالعینین محمد غلوش: found user-uploaded audio/transcript results with inconsistent rendering of the name, but no sufficiently reliable direct biographical source.
- 92 احمد شعبان: ambiguous common name; results referred to multiple possible reciters and did not securely identify this row.
- 93 ابوالوفا سعیدی: reliable results concerned محمود أبو الوفا الصعيدي, but did not establish that this is the same person as the row's shorter name; left unresolved.

Index 87 is deliberately limited to the genealogy explicitly stated in Al-Wafd: Sayyid Tayib is named as Siddiq's father; the reciter claim is attributed to Siddiq, not to Sayyid Tayib. Index 81 uses the verified Ministry of Awqaf source for row 43, consistent with the user's same-person confirmation.
