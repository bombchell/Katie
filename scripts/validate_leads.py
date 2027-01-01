#!/usr/bin/env python3
"""Validate a leads CSV against the backbone lead rules.

Stdlib only. Checks required columns, allowed enum values, score range,
and the core safety rule: only Approved + verified leads may be queued
or sent. Real lead data must never be committed to this public repo;
validate local/private copies instead.

Usage:
    python3 validate_leads.py path/to/leads.csv
"""

import argparse
import csv
import sys

REQUIRED_COLUMNS = ["name", "type", "contact_status", "approval"]

ALLOWED = {
    "type": {
        "creator_agency", "talent_group", "podcast_studio", "podcast_network",
        "esports", "convention", "live_event_studio", "av_integrator", "other",
    },
    "contact_status": {"verified", "verify_before_sending", "contact_form_only"},
    "approval": {"Pending", "Approved", "Hold", "Remove"},
    "status": {
        "researched", "drafted", "awaiting_approval", "queued", "sent",
        "follow_up_1", "follow_up_2", "replied", "booked", "held", "removed",
    },
}

SENDABLE_STATUSES = {"queued", "sent", "follow_up_1", "follow_up_2"}


def validate(path):
    errors = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            return ["file has no header row"]
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            errors.append(f"missing required columns: {', '.join(missing)}")
            return errors
        for line_no, row in enumerate(reader, start=2):
            label = row.get("name") or f"line {line_no}"
            for column, allowed in ALLOWED.items():
                value = (row.get(column) or "").strip()
                if value and value not in allowed:
                    errors.append(
                        f"{label}: {column}={value!r} not in {sorted(allowed)}"
                    )
            score = (row.get("score") or "").strip()
            if score:
                try:
                    if not 0 <= float(score) <= 100:
                        errors.append(f"{label}: score {score} outside 0-100")
                except ValueError:
                    errors.append(f"{label}: score {score!r} is not a number")
            status = (row.get("status") or "").strip()
            if status in SENDABLE_STATUSES:
                if (row.get("approval") or "").strip() != "Approved":
                    errors.append(
                        f"{label}: status {status} but approval is not Approved"
                    )
                if (row.get("contact_status") or "").strip() != "verified":
                    errors.append(
                        f"{label}: status {status} but contact is not verified"
                    )
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate a leads CSV against the backbone lead rules."
    )
    parser.add_argument("csv_path", help="Path to the leads CSV file")
    args = parser.parse_args(argv)
    errors = validate(args.csv_path)
    if errors:
        print(f"INVALID: {len(errors)} problem(s) in {args.csv_path}")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"OK: {args.csv_path} passes lead validation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
