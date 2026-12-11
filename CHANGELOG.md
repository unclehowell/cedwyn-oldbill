# Changelog

## [3.1.0] - 2026-12-11

### Rebased
- Made the evidence-first parcel/title reassessment the primary view.
- Distinguished the Parcel-B-only 1939 tenancy plan from the separate 1938 reversionary conveyance, 1969 WGR-to-BP Pension Trust transfer, 1975 conveyance and 1982–83 first registrations.
- Recorded the Court of Appeal's recital that the 1969 transfer included the farmhouse and garden as material counter-evidence that must be tested against the missing deed and plan.
- Clarified that the 1987 appeal was expressly limited to the farmhouse and garden; the rest of the possession order was not challenged on that appeal.
- Corrected the statutory references: the Land Registration and Land Charges Act 1971 amended the 1925 indemnity regime; WA231076 / WA240304 were first-registration applications under the Land Registration Act 1925; 1983 is not the title of a Land Registration Act 1983.
- Marked the 22 October 2026 gains, losses, interest, costs, party percentages and ledger as a superseded historical model. No current aggregate or party allocation is calculated.
- Added `public/data/reassessment.json` and aligned the embedded page data and ticket descriptions with the revised parcel chronology.
- Corrected the current parcel model to A1, A2, B and provisional C; removed the unsupported A3 label.
- Added the judgment's November 1982 whole-farm registration recital as a separate reconciliation issue against WA231076, WA240304 and the 2 February 1987 amalgamation application.
- Added the conditional section 70 point: the judgment discussed the possible overriding effect if Mary had already acquired title, but did not decide that she had.
- Replaced the stale damages export with an export of the evidence-first reassessment.
- Routed the catalogue sync through the apex `/api/catalogue/` path and removed Old Bill subdomain references from active app files.

### Evidence caution
- The 1939 plan's apparent Parcel B extent does not alone disprove a separate 1938 reversionary title over A2.
- The ITV Wales report is an attributed statement, not a substitute for the 1969 deed.
- The 1969 deed, 1971 abstract, 1975 conveyance, title plans, 1987 amalgamation instruments and original appeal bundle remain priority evidence.
- No conclusion of dishonesty, liability or miscarriage of justice is stated as established.

## [3.0.3] - 2026-11-29

### Fixed
- Static headline and scoreboard figures now show an em dash until JavaScript calculates them; no invented zero values are shown on first paint or with JavaScript disabled.
- Added a screen-reader-only page heading and a no-JavaScript explanation; separated the two scoreboard headings from their subtitles.
- Kept the ticket and ledger links same-site and added the generated damages data file. The unified build assembles the complete `public/` directory, including `public/data/`.

### Updated
- Refreshed the South Wales Police status note to 29 November 2026. It records only the EV-0802 / EV-0835 catalogue references for SAR 1293/26, preserves the separate unresolved-access status of internal review 1188/26, and does not infer the outcome of FOI 1264/26 after its stated deadline.
- No damages values, ticket allocations, ledger entries, or legal conclusions were changed. Uncosted time remains “to confirm”.

## [3.0.2] - 2026-10-25

### Changed
- Ingredients, not conclusions: the display label "Team Regime" is now "Team Institutions" (page, ledger notes, template, build). Data keys and ledger account names unchanged. — Sion's Tab agent

## [3.0.1] - 2026-10-24

### Improved
- Add high-contrast `:focus-visible` treatment for links, buttons, summaries and controls so the double-comb chart and ticket desk are easier to use by keyboard.
- Keep the schedule explicitly labelled as draft for legal review; gains and losses remain alternative measures, not a total to be added together.

### Validated
- Recomputed sums from `damages.json`: gains low/mid/high and losses low/mid/high match the published totals.
- All 10 loss allocations sum to 100%; the ledger’s heads total matches the loss mid total (£4,538,472); the current and reopened books balance.
- This validates internal arithmetic only, not the legal merits, valuations, causation or liability assumptions.
