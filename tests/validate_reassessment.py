#!/usr/bin/env python3
"""Regression checks for the Old Bill evidence-first reassessment."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def embedded_object(source: str, marker: str):
    marker_at = source.find(marker)
    if marker_at < 0:
        raise AssertionError(f"Missing embedded data marker: {marker}")
    start = source.find("{", marker_at + len(marker))
    if start < 0:
        raise AssertionError(f"Missing JSON object after {marker}")

    depth = 0
    in_string = False
    escaped = False
    end = -1
    for pos in range(start, len(source)):
        char = source[pos]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        else:
            if char == '"':
                in_string = True
            elif char in "{[":
                depth += 1
            elif char in "}]":
                depth -= 1
                if depth == 0:
                    end = pos + 1
                    break

    if end < 0:
        raise AssertionError(f"Unterminated embedded object: {marker}")
    return json.loads(source[start:end])


def check(condition: bool, message: str):
    if not condition:
        raise AssertionError(message)


def main():
    damages = load_json(PUBLIC / "data" / "damages.json")
    reassessment = load_json(PUBLIC / "data" / "reassessment.json")
    tickets = load_json(PUBLIC / "data" / "tickets.json")
    ledger = load_json(PUBLIC / "data" / "ledger.json")
    central = load_json(PUBLIC / "data" / "central.json")
    html = (PUBLIC / "index.html").read_text(encoding="utf-8")
    template = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")

    check(damages.get("schema") == "oldbill-damages/2", "damages schema must be v2")
    check(damages.get("model_status") == "superseded-historical-model",
          "old monetary schedule must be marked superseded")
    check(damages.get("assessment") == reassessment,
          "damages.json assessment must match reassessment.json")
    check(reassessment.get("quantification", {}).get("current_total") is None,
          "there must be no current aggregate total")
    check(reassessment.get("quantification", {}).get("status") == "No current total calculated",
          "no-current-total status must be explicit")

    parcels = {item.get("id") for item in reassessment.get("parcels", [])}
    check(parcels == {"A1", "A2", "B", "C"},
          f"unexpected working parcel identifiers: {sorted(parcels)}")
    check("A3" not in html and "A3" not in template, "unsubstantiated A3 label must not return")

    instruments = reassessment.get("instrument_distinctions", [])
    tenancy = next((item for item in instruments
                    if item.get("instrument", "").startswith("18 May 1939")), None)
    check(tenancy is not None, "1939 instrument distinction is missing")
    check("not a freehold conveyance" in tenancy.get("cannot_show", ""),
          "1939 agreement must not be presented as a freehold conveyance")

    rec = reassessment.get("registration_reconciliation", {})
    check("WA231076" in rec.get("registration_records", "")
          and "WA240304" in rec.get("registration_records", "")
          and "2 February 1987" in rec.get("registration_records", ""),
          "1982–87 registration chronology reconciliation is incomplete")
    check("whole farm" in rec.get("judgment", "").lower(),
          "1987 judgment's November 1982 whole-farm recital is missing")

    chronology = {item.get("date"): item for item in reassessment.get("chronology", [])}
    check("farmhouse and garden" in chronology.get("1969-12", {}).get("event", "").lower(),
          "1969 farmhouse-and-garden recital must remain visible")
    check("expressly limited" in reassessment.get("editorial_status", {}).get("appeal_scope", ""),
          "1987 appeal scope must remain explicit")
    check("did not decide" in reassessment.get("editorial_status", {}).get(
        "conditional_overriding_interest", ""),
          "conditional section 70 point must not become a finding of title")

    r04 = next((item for item in tickets.get("tickets", []) if item.get("id") == "R-04"), None)
    w04 = next((item for item in tickets.get("tickets", []) if item.get("id") == "W-04"), None)
    check(r04 is not None and "BP Pension Trust" in r04.get("what", ""),
          "1969 transfer ticket must distinguish BP Pension Trust")
    check(w04 is not None and "expressly limited" in w04.get("what", ""),
          "1987 appeal ticket must carry the correct scope")

    check(ledger.get("model_status") == "superseded-historical-model",
          "historic Beancount ledger must be marked superseded")
    check(central.get("source") == "https://bucklerfamily.estate/api/catalogue",
          "central catalogue cache must use apex API URL")

    check('<link rel="canonical" href="https://bucklerfamily.estate/oldbill/">' in html,
          "canonical app URL must be the apex /oldbill/ path")
    check('<details id="historic-model"' in html and '<details id="historic-index"' in html,
          "historic monetary model and issue index must be collapsed by default")
    check('href="data/reassessment.json"' in html,
          "structured reassessment JSON link is missing")

    embedded_t = embedded_object(html, "const T=")
    embedded_l = embedded_object(html, ", L=")
    embedded_d = embedded_object(html, ", D=")
    check(embedded_t == tickets, "embedded ticket data differs from tickets.json")
    check(embedded_l == ledger, "embedded ledger data differs from ledger.json")
    check(embedded_d == damages, "embedded damages data differs from damages.json")

    public_files = [path for path in PUBLIC.rglob("*") if path.is_file()]
    banned = [
        "says", "claims", "according to", "hearsay", "unverified", "alleged",
        "fraud", "stolen", "branwen", "sion", "disclaimer", "not a finding",
        "subject to", "illustrative", "roi", "cagr", "co-financier", "investor",
    ]
    for path in public_files:
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() in {".html", ".htm"}:
            text = re.sub(r'<section data-verbatim="legal-test">[\s\S]*?</section>', " ", text)
        text = re.sub(r"https?://[^\s\"'<>)]*", " ", text)
        lowered = text.lower()
        for word in banned:
            pattern = re.compile(r"(?<![a-z])" + re.escape(word) + r"(?![a-z])", re.I)
            check(not pattern.search(lowered),
                  f"editorial gate word {word!r} found in {path.relative_to(ROOT)}")
        check(not re.search(r"https?://[^/\"']+\.bucklerfamily\.estate", text, re.I),
              f"subdomain URL found in {path.relative_to(ROOT)}")

    print("Old Bill evidence-first reassessment checks passed.")


if __name__ == "__main__":
    main()
