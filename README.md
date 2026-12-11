# Old Bill — Who Gained, Who Lost

The Old Bill app presents a draft damages schedule, ticket desk and double-entry cost ledger for Great House Farm (Tŷ Mawr). It is a research and legal-review working document, not a court assessment or a finding of liability.

**Canonical public address:** https://bucklerfamily.estate/oldbill/ . Do not use or publish an Old Bill subdomain.

## Source and deployment

This repository's `main` branch is the authoritative source for the app. The central `bucklerfamily.estate` split-repository registry assigns it to `/oldbill/` with `public/` as the published root. The active central `unclehowell/bucklerfamily-estate` build assembles this app from its dedicated repository `main` branch; a change merged here does not, by itself, publish the site.

The old `unclehowell/cedwyn:oldbill` branch is a legacy compatibility/build mirror, not the editing source. Site publication is controlled by `unclehowell/bucklerfamily-estate`'s `.github/workflows/build.yml` workflow (historical display name: `build-cedwyn`) and its `site` branch. `unclehowell/cedwyn` is the retired central repository and is not the active build source. Do not edit the mirror or publish directly from this repository.

## Build and data

- `python3 tools/build.py` validates the ledger and schedule, writes `public/index.html`, and regenerates `public/data/tickets.json`, `ledger.json` and `damages.json` from the source tables in `tools/build.py` and the page structure in `tools/template.html`.
- `tools/sync_central.py` refreshes `public/data/central.json` from the read-only central catalogue API. That file is derived and must not be edited by hand.
- `public/current-costs.csv` is a dated activity log. A row marked “to confirm” is not a monetary value and must not be converted into one without a supported hour count or fee record.

## Editorial and calculation controls

The £24/hour rate is the stated Civil Procedure Rules, Practice Direction 46, paragraph 3.4 rate used in this working schedule; it is not evidence that any particular hours were incurred. Keep unrecorded hours and fees as “to confirm”. The arithmetic checks establish internal consistency only. They do not prove title, liability, causation, valuation, entitlement or the legal merits of any proposed claim. Evidence references must remain traceable, and catalogue descriptions must not be presented as documents read.

Generated files under `public/` should be kept in sync with their source template and build script. When editing page structure, update `tools/template.html` and regenerate or identically update `public/index.html`; verify the resulting page and its JSON links after the unified site build.
