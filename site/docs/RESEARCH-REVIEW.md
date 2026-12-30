# Madaris research and review protocol

This is an offline workflow for improving the encyclopedia without turning leads into asserted facts. It describes process; it does **not** certify any biography or recording. The current corpus documents 96 source-list rows, not 96 confirmed distinct people. In particular, keep rows 43 and 81: the confirmed identity overlap is a review note, not permission to delete, silently merge, or rewrite either source row.

## Record model and machine checks

`../data.json` is an array of records: `index`, `name`, `aliases`, `claims`, `sources`, `recordings`. Each claim carries parallel `fa`, `ar`, and `en` text, a `section`, a `confidence`, and record-local `source_ids`. Each source has an `id`, bibliographic metadata, an access date, and a credibility/limitations note. Recordings have provider links and explicit attribution/rights notes; unknown event place/date are represented as `null`.

Run from `site/`:

```sh
python3 tools/validate_data.py
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

`tools/data.schema.json` is the JSON Schema structural contract; `tools/validate_data.py` adds cross-record checks JSON Schema cannot conveniently enforce here (unique record indexes, source-ID uniqueness within a record, and claim references resolving to that same record's sources). Default checks are offline and dependency-free. Warnings mark research gaps; `--strict` makes those warnings fail a run. The regression tests protect the present 96-row inventory and the documented 43/81 relation. If a source-list revision is authorized, consciously update that inventory test rather than deleting it as a shortcut.

A successful run means only that the data shape and citation links passed. It does not check whether a URL is live, whether a source is independent or reliable, whether the claim is true, whether translations match, or whether a recording is authentic/licensed. Do not describe a green test as fact-checking or publication approval.

## Staged research workflow

1. **Keep the source-list record intact.** Preserve index, supplied name, ordering, and spelling unless a separately documented, reviewable correction is approved. Do not infer a distinct person merely from a distinct row, or deduplicate based only on similar names. Keep known ambiguity visible.
2. **Capture a source before drafting a claim.** Save the exact page/document title, named publisher/author where available, source language, publication date (use `null` when unknown), direct URL, and the day it was actually checked (`accessed`, ISO `YYYY-MM-DD`). Describe what was directly seen, what was quoted/reported second-hand, inaccessible content, and known dependence on other sources. A search-result snippet is a lead, not equivalent to an inspected article.
3. **Atomize claims.** One independently checkable proposition per claim. Connect it through `source_ids` to source entries in the same record; never point to a source in a different reciter's record. Add the source record before citing it. A URL alone is not evidence that it supports every sentence in a record.
4. **Assess evidence, not source count.** Track whether sources are primary, institutional, journalistic, derivative, or first-person recollection; identify their source chains. Several pages copying one biography are not independent corroboration. Prefer direct archival or institutional material for dates and official milestones, while stating when it remains unavailable. Attribute recollections and disputed reports instead of flattening them into fact.
5. **Use confidence labels cautiously.** `confirmed`, `supported`, and `disputed` are existing data labels, not statistical probabilities and not a substitute for a written rationale. Keep material disagreement visible in claim text and source notes; do not resolve it by choosing the most repeated date without examining independence. If evidence is insufficient, leave the file pending or explicitly qualified rather than inventing a claim/source.
6. **Translate after the evidence is settled.** Keep `fa`, `ar`, and `en` semantically aligned: preserve uncertainty, attribution, dates, and the distinction between reported and directly established facts in every language. Have a fluent human review important wording; tests only enforce non-empty strings.
7. **Review recordings separately from biographies.** Record the provider's catalogue metadata and direct provider page separately from any claim about historical provenance. Treat the provider's attribution as attribution, not independent proof of voice, location, date, or event. State unknown place/date as `null`. A link is not a license: record the provider's rights statement and any limits, and do not download, mirror, or imply reuse permission without independently checking rights for the specific recording.
8. **Review and stage changes.** Make small, attributable edits. Re-run the offline validator and tests, then review the exact diff against the source. A second reviewer should inspect source support, translations, ambiguities, and recording-rights language. Keep research leads, verified evidence, and unresolved questions distinguishable. Do not claim whole-corpus verification while any records remain unresearched.

## Credentials, privacy, and static publishing

This project is a static client-side site. A credential or API secret placed in HTML, JavaScript, JSON shipped to the browser, or a public repository is not secret: anyone who can fetch the files can read it. Never add passwords, personal access tokens, private keys, or account recovery material to this project, its history, or a published artifact. Keep any deployment credential in the hosting platform's protected secret store, give it the narrowest permissions needed, and do not expose it to untrusted pull-request code. Public source does not need a runtime sign-in credential to render a static page; use an access-controlled service, not a front-end password check, for truly private material.

GitHub Pages caveats checked against GitHub's official documentation on 2026-12-30:

- Pages is public on the internet, even when its source repository is private (where the plan permits private-repository Pages). A private repository is therefore **not** a private audience or a way to publish confidential biographies safely.
- GitHub Free personal accounts require a public repository for Pages; eligible paid/organization plans have different options. Confirm the account's current plan and repository settings at publication time.
- Pages can publish from a selected branch/folder or with a GitHub Actions workflow. For an Actions artifact, the site entry file must be at the artifact root. A deployment method is not an access-control layer.
- Public repositories and workflows are visible; be deliberate about what is committed and logged. Treat workflow permissions and third-party actions as part of the credential boundary. Do not grant secrets to untrusted pull-request code.

Official references:

- [Creating a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
- [Configuring a publishing source for GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Setting repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)
- [Managing GitHub Actions settings for a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)

Re-check the official plan and publishing documentation before actually publishing; the notes above describe the documentation consulted, not the current account's configuration or the status of any deployment.
