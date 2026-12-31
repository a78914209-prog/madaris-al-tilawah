# GitHub Pages publishing and administration

## What this workflow publishes

The site is static. The workflow runs the offline validator, its regression tests, and JavaScript syntax checks on pushes and pull requests. It deploys only after a successful run on the repository's **default branch** (or a manual run on that branch). Pull requests never deploy.

The upload is the complete static site built into `_site/`: named landing pages, all 96 direct profile routes, shared styles and scripts, public `data.json`, and the sitemap/404 page. The builder first requires `data.js` to match `data.json`; both are public and should contain only material intended for public viewing. Source validators, tests and the release archive are not uploaded. A public Pages site is not made private by keeping its source repository private.

Local asset references in `index.html` are relative, so they work on a project site below `https://OWNER.github.io/REPOSITORY/` as well as at a user/organization site root. Do not change them to root-absolute paths such as `/app.js` unless the deployment model is deliberately changed.

## Activate GitHub Pages

1. Push this repository, including `.github/workflows/pages.yml`, to GitHub. The workflow detects the default branch; no branch-name edit is needed.
2. In the repository, open **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**. Do not choose branch-folder publishing for this workflow.
3. Keep the `github-pages` environment used by the workflow. GitHub creates it on first deployment if needed. For extra protection, configure its deployment branch rule so only the default branch may deploy.
4. Check **Actions → Validate and deploy Madaris**. A pull-request run should validate and package but not deploy. After a successful default-branch run, the deployment job reports the Pages URL; for a project repository it normally has the `/REPOSITORY/` suffix.

If the workflow is started manually, select the default branch. Its deploy condition rejects other refs. The workflow needs no personal access token, password, or repository secret: validation gets read-only repository access, while the separate deploy job receives only `contents: read`, `pages: write`, and `id-token: write`.

## Edit content safely in GitHub

GitHub's built-in editor is suitable for an authorized maintainer to propose a change without a local toolchain:

1. Open `site/data.json` on GitHub, choose **Edit**, and make a small, source-backed change. Preserve the supplied record ordering and identity notes unless an approved correction says otherwise.
2. Keep `site/data.js` synchronized with `site/data.json`; the browser loads `data.js`, while the Python validator and regression tests check `data.json`. A green CI run does not prove those two files match, verify the truth of a claim, validate translations, or establish recording rights.
3. Commit the edit to a **new branch** and open a pull request. Review the exact diff, cited source IDs, direct source URLs and limitations, translations, and any recording/rights wording. Merge only after checks pass and a human review is complete.
4. In repository **Settings → Rules** (or **Branches**, depending on the GitHub UI), protect the default branch: require pull requests, at least one independent approval where available, and the **Validate and package** status check. Consider dismissing stale approvals after new commits. A sole maintainer should not treat self-approval as independent review.

Only people granted repository write access can edit or merge. GitHub Pages itself has no app-level sign-in: a client-side password or hidden front-end key would not protect a static site. Treat everything in the published files and repository history as public; never commit credentials, private source material, or anything that must remain confidential. Use a real access-controlled backend for private content, not a browser-side password check.

## Checks

From the repository root, the workflow runs:

```sh
python site/tools/validate_data.py site/data.json
python -m unittest discover -s site/tools -p 'test_*.py' -v
node --check site/app.js
node --check site/data.js
```

The validator intentionally reports research-gap warnings without failing the deployment; structural/citation errors and failed regression tests block it. A passing result is not independent fact-checking or publication approval. See [RESEARCH-REVIEW.md](RESEARCH-REVIEW.md) for the research protocol.

## Refreshing the checked-in release package

The Pages workflow restores the checksummed source archive before validation. Any reviewed changes to allow-listed runtime or test files must therefore be repackaged, or the workflow would restore the older copy over them. From the repository root, after making the source changes, run:

```sh
python site/tools/package_v2_release.py
python site/tools/restore_v2_release.py
python -m unittest discover -s site/tools -p 'test_*.py' -v
python site/tools/build_v2.py --output /tmp/madaris-site-check
```

The packager reads only the allow-list in `restore_v2_release.py` and regenerates `v2-work/release-transfer/manifest.json` plus its numbered fragments. Review the source changes and package diff together; do not publish the generated package until the restore, tests, and static build pass. No commit, push, or deployment is performed by these local commands.
