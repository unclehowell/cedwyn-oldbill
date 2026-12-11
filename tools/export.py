#!/usr/bin/env python3
"""Export the current evidence-first reassessment for offline review.

The 22 October 2026 monetary schedule is superseded and is deliberately not
exported as a current damages schedule. The authoritative export source is
REASSESSMENT.md.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "REASSESSMENT.md"


def main() -> int:
    parser = argparse.ArgumentParser(description="Export the current Old Bill evidence-first reassessment.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path.home() / "files" / "oldbill",
        help="destination directory (default: ~/files/oldbill)",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        print(f"Missing reassessment source: {SOURCE}", file=sys.stderr)
        return 2

    try:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        destination = args.output_dir / "reassessment.md"
        shutil.copyfile(SOURCE, destination)
    except OSError as exc:
        print(f"Could not export reassessment: {exc}", file=sys.stderr)
        return 1

    print(f"Exported current evidence-first reassessment: {destination}")
    print("No historical damages total or party allocation has been exported as a current figure.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
