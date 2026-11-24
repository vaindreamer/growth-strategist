"""Push leads to Google Sheets (and always to a local CSV as a backup).

Setup: create a Google Cloud service account, download its JSON key, enable the
Google Sheets API, and share your spreadsheet with the service account's email
(Editor). See README.md.
"""
from __future__ import annotations

import csv
import os

COLUMNS = [
    "Status", "Tier", "Priority", "Need Score", "Fit Score", "Business", "Niche", "Category",
    "City", "State", "Phone", "Email", "Other Emails", "Website", "Has Website",
    "Facebook", "Instagram", "TikTok", "LinkedIn", "YouTube", "X/Twitter", "Social Count",
    "Rating", "Reviews", "Top Issue", "All Issues", "Site Builder", "Load Time (s)",
    "Mobile Friendly", "HTTPS", "Online Booking", "Offer", "Email Subject", "Email Body",
    "DM Script", "Google Maps", "Address", "Search Query", "Place ID",
]


def write_csv(rows: list[dict], path: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def push_to_sheet(rows: list[dict], spreadsheet_id: str, worksheet: str, credentials_path: str) -> int:
    """Append leads whose Place ID isn't already in the sheet. Returns how many were added."""
    import gspread

    gc = gspread.service_account(filename=credentials_path)
    sh = gc.open_by_key(spreadsheet_id)
    try:
        ws = sh.worksheet(worksheet)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=worksheet, rows=1000, cols=len(COLUMNS))

    existing = ws.get_all_values()
    if not existing:
        ws.append_row(COLUMNS, value_input_option="RAW")
        ws.freeze(rows=1)
        header, known_ids = COLUMNS, set()
    else:
        header = existing[0]
        pid_col = header.index("Place ID") if "Place ID" in header else None
        known_ids = {r[pid_col] for r in existing[1:] if pid_col is not None and len(r) > pid_col}

    new_rows = [r for r in rows if r["Place ID"] not in known_ids]
    if new_rows:
        values = [[_cell(r.get(c, "")) for c in header] for r in new_rows]
        ws.append_rows(values, value_input_option="RAW")
    return len(new_rows)


def _cell(v) -> str:
    if v is None:
        return ""
    s = str(v)
    return s[:49000]  # Sheets cell limit is 50,000 chars
