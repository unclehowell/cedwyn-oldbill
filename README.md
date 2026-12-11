# Old Bill — Who Gained, Who Lost

Old Bill is an evidence-first public-interest research record about the Great House Farm (Tŷ Mawr) title history, parcel boundaries, registrations, possession proceedings and the 1987 appeal. The former numerical damages / gains model is preserved for audit only and is marked superseded; there is no current claim total or allocation of liability.

**Canonical public address:** https://bucklerfamily.estate/oldbill/ . Do not use or publish an Old Bill subdomain.

## Source and deployment

This repository's `main` branch is the authoritative source for the app. The central `bucklerfamily.estate` split-repository registry assigns it to `/oldbill/` with `public/` as the published root. The active central `unclehowell/bucklerfamily-estate` build assembles this app from its dedicated repository `main` branch; a change merged here does not, by itself, publish the site.

The old `unclehowell/cedwyn:oldbill` branch is a legacy compatibility/build mirror, not the editing source. Site publication is controlled by `unclehowell/bucklerfamily-estate`'s `.github/workflows/build.yml` workflow (historical display name: `build-cedwyn`) and its `site` branch. `unclehowell/cedwyn` is the retired central repository and is not the active build source. Do not edit the mirror or publish directly from this repository.

## Build and data

- `python3 tools/build.py` validates the historic ledger and generates `public/index.html`, `public/data/tickets.json`, `ledger.json`, `damages.json` and `reassessment.json` from `tools/build.py`, `tools/damages.py`, `ledger/main.beancount` and `tools/template.html`.
- `tools/sync_central.py` refreshes `public/data/central.json` from the read-only central catalogue API. That file is derived and must not be edited by hand.
- `public/current-costs.csv` is a dated activity log. A row marked “to confirm” is not a monetary value and must not be converted into one without a supported hour count or fee record.

## Editorial and calculation controls

The current working model is the evidence-first reassessment dated 11 December 2026. Its parcel identifiers A1, A2, B and provisional C are working identifiers pending plan overlay. A surviving plan for DBDT/123/7 appears to show Parcel B only; it does not alone establish the extent of WGR's 1938 reversion or disprove the 1987 judgment's recital that the 1969 WGR-to-BP Pension Trust transfer included the farmhouse and garden.

The 1971 Land Registration and Land Charges Act amended the Land Registration Act 1925 indemnity regime; it was not itself a conveyance. WA231076 and WA240304 are 1982–83 first-registration applications under the 1925 Act; “1983” is not the title of a Land Registration Act 1983. The 2 February 1987 entry is an amalgamation application date until the effective registration and plans are established. The 1987 judgment's whole-farm registration recital must be reconciled with the separate WA231076 / WA240304 record. The appeal in BP Properties Ltd v Buckler [1987] EWCA Civ 2 was limited to the farmhouse and garden; the rest of the possession order was not challenged on that appeal.

The 22 October 2026 figures remain in the data and ledger solely as a superseded historical model. They must not be republished as current totals, profit, loss, claim value or defendant allocation. The £24/hour rate is a reference point only; unrecorded hours remain “to confirm”. Actual sale prices are transactions, not automatically profits; project cash is not automatically recoverable litigation cost. Causation, title, valuation, entitlement, limitation and remedy must each be assessed separately. No current aggregate is calculated until the relevant deeds, plans and evidence support one.

Generated files under `public/` should be kept in sync with their source template and build script. When editing page structure, update `tools/template.html` and regenerate or identically update `public/index.html`; verify the evidence-first section, superseded-model labels and all JSON links after the unified site build. See [REASSESSMENT.md](REASSESSMENT.md) for the current evidence sequence and proof priorities.
