# Old Bill — data architecture (owner direction, 27 Dec 2026)

- **Flywheel:** `.github/workflows/sync-central.yml` every 6 hours pulls this app's
  slice from the central catalogue; `public-hold-safety.yml` guards the hold on
  every public change. Daily-refresh registry entry: `oldbill` in the central repo.
- **Central database:** the catalogue at https://cedwyn.bucklerfamily.estate/api/catalogue
- **This app's slice:** `public/data/central.json` — only the records this app cites
  (7 records, fields id/kind/title/date_display/date_sort/status/page), derived and
  read-only, rewritten by `tools/sync_central.py` only on change. Never hand-edited;
  no duplication of catalogue content beyond those fields.
- **Manifest:** `public/data/slice-manifest.json` names the slice, its record IDs,
  hash and sync route, so the union of all apps' slices can rebuild the cited rows
  of the centre if the centre is ever lost (semi-federated, RAID-like).
- **Client cache:** the holding page is static with no script (hold test), so the
  browser HTTP cache is the cache. When the hold lifts: versioned fetch of
  `data/central.json` with a localStorage fallback copy.
- **Fallback mirror:** `.github/workflows/pages-mirror.yml` publishes `public/` to
  https://unclehowell.github.io/cedwyn-oldbill/ (404 on 27 Dec 2026 — Pages source
  must be set to GitHub Actions once, then verify rendered).
- **Public hold stays:** no money figures, no working schedule artifacts; guard
  tests in `tests/test_public_hold.py` and the central build check must pass.
