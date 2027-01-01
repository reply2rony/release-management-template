#!/usr/bin/env python3
"""Starter learning template: summarise a release register CSV.

Sample / demo only. Reads release-management-template.csv (or a path
given as the first argument) and prints counts by release type, status,
environment, and how many planned releases still need approval.
"""
import csv
import sys
from collections import Counter
from pathlib import Path


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("release-management-template.csv")
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print(f"Release records: {len(rows)}")
    for field in ("release_type", "status", "environment"):
        counts = Counter(row[field] for row in rows)
        print(f"\nBy {field}:")
        for key, count in sorted(counts.items()):
            print(f"  {key}: {count}")

    pending = [r for r in rows if r["approval_status"] == "Pending"]
    print(f"\nReleases pending approval: {len(pending)}")


if __name__ == "__main__":
    main()
