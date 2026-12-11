# Old Bill — Great House Farm title and parcel review

**Canonical address:** https://bucklerfamily.estate/oldbill/  
Do not publish or link an Old Bill subdomain.

## Current purpose

Old Bill is an evidence-first research page for the Great House Farm (Tŷ Mawr) parcel and title history, possession proceedings, registrations and the 1987 appeal. It is not a damages valuation, a finding of liability or a determination that any person acted dishonestly.

The former financial model dated 22 October 2026 remains in the repository and generated data solely as a historical audit trail. It is marked superseded, collapsed by default in the interface and must not be presented as the current value of a claim, loss or gain. There is no current aggregate or allocation of liability.

## Current parcel model

| Identifier | Working description | Status |
|---|---|---|
| A1 | Northern woodland / wider northern ground | Working parcel, boundaries to be overlaid |
| A2 | Manor farmhouse and garden | Separate historic registration and main 1987 appeal subject |
| B | Eastern fields | The surviving DBDT/123/7 plan appears to concern this parcel |
| C | South-east / southern green ground, later associated with VG41 | Provisional; extent and title remain unresolved |

The parcel labels are research identifiers until the original deeds, schedules and plans are plotted on a common scale.

## Instrument distinction

- **1938 WGR reversionary conveyance:** establishes what land and rights Western Ground Rents actually acquired, if the original deed and plan confirm it.
- **18 May 1939 DBDT/123/7 tenancy agreement:** a tenancy instrument, not a freehold conveyance. Its surviving plan appears to relate to Parcel B. It cannot alone establish the extent of the 1938 freehold reversion or the 1969 transfer.
- **December 1969 WGR–BP Pension Trust transfer:** the 1987 judgment records that it included the farmhouse and garden. The original deed and plan remain essential.
- **23 May 1975 BP Pension Trust–BP Properties conveyance:** must be compared with the 1969 deed and the WA240304 registration material.

The ITV Wales statement about a 1969 freehold purchase is an attributed report. It must be compared with the deed, 1971 abstract and 1975 conveyance. The judgment's 1969 recital is material counter-evidence to a simple theory that the 1969 purchase covered only Parcel B.

## Registration and court chronology

The 1987 judgment records BP Properties as registered proprietor of the whole farm from November 1982. The current registration record separately identifies WA231076 (30 November 1982), WA240304 (23 February 1983, farmhouse and garden) and an application dated 2 February 1987 to amalgamate the two titles. These entries may be reconcilable. The historical registers, filed plans, application documents, effective amalgamation date and 1986–87 court bundle are needed to establish how.

The 1987 appeal was expressly confined to the farmhouse and garden. The remainder of the 1955 possession order was not challenged on that appeal. The judgment is therefore not a parcel-by-parcel determination of the wider land.

The 1971 statute is the Land Registration and Land Charges Act 1971, which amended the indemnity scheme under the Land Registration Act 1925. WA231076 and WA240304 were first-registration applications under the Land Registration Act 1925; “1983” is an application year, not a Land Registration Act 1983. Section 70 of the 1925 Act dealt with specified limitation and actual-occupation rights. The judgment discussed the possible effect if Mary had acquired title by adverse possession, but did not decide that she had.

## Build and data flow

- `tools/damages.py` contains the historical numerical model and the current structured reassessment.
- `tools/build.py` generates the public HTML page and its ticket, ledger, damages and reassessment JSON files.
- `tools/template.html` is the page template. Keep it synchronised with generated `public/index.html`.
- `tools/sync_central.py` reads the apex API at `https://bucklerfamily.estate/api/catalogue/` and updates the derived read-only `public/data/central.json`.
- `ledger/main.beancount` and `public/ledger/main.beancount` are the superseded historic ledger only.
- `tools/export.py` exports the current `REASSESSMENT.md`; it no longer exports the old monetary schedule as current.

### Rebuild

```sh
python3 tools/to_beancount.py
bean-check ledger/main.beancount
python3 tools/build.py
python3 tools/export.py
```

The build verifies ledger consistency and rejects specified editorial terms from public output, apart from the verbatim legal-test section. Its balancing checks establish arithmetic consistency only; they do not prove title, liability, causation, valuation or entitlement.

## Acceptance checks

- Current public display is evidence-first and gives no current aggregate.
- Previous financial figures are marked superseded everywhere they remain.
- A1 / A2 / B / provisional C are the only current parcel identifiers.
- 1939 tenancy scope, 1938 reversion, 1969 sale, 1975 transfer, first registrations, amalgamation application and appeal scope are kept distinct.
- Apex URLs only; no Old Bill, Cedwyn, accounts or research subdomain links.
- Public JSON, embedded page data and the structured reassessment remain synchronised.
