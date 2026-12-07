#!/usr/bin/env python3
"""Starter learning template: summarise a new-starter IT checklist CSV.

Usage:
    python3 scripts/checklist-summary.py new-starter-it-checklist.csv
    python3 scripts/checklist-summary.py new-starter-it-checklist.csv --as-of 2026-12-07

Reads a CSV with columns: task_id, phase, category, task, owner,
status, due_date, completed_date, note.
Phase must be one of: Before Day One, Day One, First Week, First Month.
Category must be one of: Account, Device, Email, Applications,
Access & Security, Day One. Status must be one of: Done, Pending,
Blocked, Not Needed. Prints the total tasks, the counts by phase and
by status, the blocked tasks, and the tasks overdue as of the reference
date. Sample data only; it is not a production tool. Always verify the
tasks against the real systems before trusting them.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_PHASES = ("Before Day One", "Day One", "First Week", "First Month")
VALID_CATEGORIES = ("Account", "Device", "Email", "Applications",
                    "Access & Security", "Day One")
VALID_STATUSES = ("Done", "Pending", "Blocked", "Not Needed")


def parse_date(text, line_no):
    if not text.strip():
        return None
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        print(f"Line {line_no}: bad date {text!r} (expected YYYY-MM-DD)",
              file=sys.stderr)
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to the checklist CSV")
    parser.add_argument("--as-of", default=None,
                        help="Reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    if args.as_of:
        try:
            today = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Bad --as-of date {args.as_of!r} (expected YYYY-MM-DD)",
                  file=sys.stderr)
            return 2
    else:
        today = datetime.date.today()

    rows = []
    errors = []
    with open(args.csv_file, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        expected = {"task_id", "phase", "category", "task", "owner",
                    "status", "due_date", "completed_date", "note"}
        if set(reader.fieldnames or []) != expected:
            print(f"Unexpected columns: {reader.fieldnames}", file=sys.stderr)
            print(f"Expected: {sorted(expected)}", file=sys.stderr)
            return 2
        for line_no, row in enumerate(reader, start=2):
            if row["phase"] not in VALID_PHASES:
                errors.append(f"Line {line_no}: bad phase {row['phase']!r}")
            if row["category"] not in VALID_CATEGORIES:
                errors.append(f"Line {line_no}: bad category {row['category']!r}")
            if row["status"] not in VALID_STATUSES:
                errors.append(f"Line {line_no}: bad status {row['status']!r}")
            row["_due"] = parse_date(row["due_date"], line_no)
            row["_done"] = parse_date(row["completed_date"], line_no)
            rows.append(row)

    if errors:
        print("Problems found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(rows)
    by_phase = defaultdict(int)
    by_status = defaultdict(int)
    for row in rows:
        by_phase[row["phase"]] += 1
        by_status[row["status"]] += 1

    blocked = [r for r in rows if r["status"] == "Blocked"]
    overdue = [r for r in rows
               if r["status"] == "Pending" and r["_due"] and r["_due"] < today]
    no_owner = [r for r in rows if not r["owner"].strip()]

    print(f"New starter IT checklist summary (as of {today})")
    print(f"Total tasks: {total}")
    print("By phase:")
    for phase in VALID_PHASES:
        print(f"  {phase}: {by_phase[phase]}")
    print("By status:")
    for status in VALID_STATUSES:
        print(f"  {status}: {by_status[status]}")
    print(f"Blocked tasks: {len(blocked)}")
    for r in blocked:
        print(f"  {r['task_id']} — {r['task']} ({r['phase']}, {r['note']})")
    print(f"Overdue tasks: {len(overdue)}")
    for r in overdue:
        print(f"  {r['task_id']} — {r['task']} (due {r['due_date']}, "
              f"owner {r['owner'] or 'unassigned'})")
    print(f"Tasks with no owner: {len(no_owner)}")
    for r in no_owner:
        print(f"  {r['task_id']} — {r['task']} ({r['phase']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
