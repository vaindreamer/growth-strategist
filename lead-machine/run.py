#!/usr/bin/env python3
"""Lead machine command line.

  python run.py                                  # run every campaign in config.json
  python run.py --niche fitness --query "personal trainer" --city "Austin, TX"
  python run.py --no-sheet                       # CSV only

Needs GOOGLE_PLACES_API_KEY, and for Sheets, GOOGLE_SHEETS_CREDENTIALS (path to
the service-account JSON, default: service-account.json).
"""
import argparse
import json
import os
import sys
from collections import Counter
from datetime import datetime

from leadgen import pipeline, sheets


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--niche", help="fitness | beauty | coaching (use with --query and --city)")
    ap.add_argument("--query", action="append", help="search term; repeatable")
    ap.add_argument("--city", action="append", help='e.g. "Austin, TX"; repeatable')
    ap.add_argument("--max-per-query", type=int, default=60, help="up to 60 (Google's cap)")
    ap.add_argument("--no-sheet", action="store_true", help="skip Google Sheets, write CSV only")
    args = ap.parse_args()

    api_key = os.environ.get("GOOGLE_PLACES_API_KEY")
    if not api_key:
        print("Set GOOGLE_PLACES_API_KEY first (see README.md).", file=sys.stderr)
        return 1
    if not os.path.exists(args.config):
        print(f"{args.config} not found. Copy config.example.json to config.json and edit it.", file=sys.stderr)
        return 1
    with open(args.config) as f:
        config = json.load(f)

    if args.query or args.city or args.niche:
        if not (args.query and args.city):
            print("--query and --city are both needed for a one-off run.", file=sys.stderr)
            return 1
        config["campaigns"] = [{"niche": args.niche or "", "queries": args.query, "cities": args.city}]

    print("Searching Google Places...")
    try:
        rows = pipeline.run(config, api_key, max_per_query=args.max_per_query)
    except RuntimeError as e:
        print(f"\nStopped: {e}", file=sys.stderr)
        return 1

    path = f"output/leads-{datetime.now():%Y%m%d-%H%M}.csv"
    sheets.write_csv(rows, path)
    tiers = Counter(r["Tier"] for r in rows)
    with_email = sum(1 for r in rows if r["Email"])
    no_site = sum(1 for r in rows if r["Has Website"] == "No")
    print(f"\n{len(rows)} leads | HOT {tiers['HOT']}  WARM {tiers['WARM']}  COLD {tiers['COLD']} | "
          f"{with_email} with email | {no_site} without a working website")
    print(f"CSV saved: {path}")

    gs = config.get("google_sheet", {})
    if not args.no_sheet and gs.get("spreadsheet_id") and "PASTE" not in gs["spreadsheet_id"]:
        creds = os.environ.get("GOOGLE_SHEETS_CREDENTIALS", "service-account.json")
        added = sheets.push_to_sheet(rows, gs["spreadsheet_id"], gs.get("worksheet", "Leads"), creds)
        print(f"Google Sheet: {added} new leads added (duplicates skipped)")
    elif not args.no_sheet:
        print("Google Sheet not configured; set google_sheet.spreadsheet_id in config.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
