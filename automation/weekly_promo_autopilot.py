#!/usr/bin/env python3
"""
Loop & Frame — Hands-Free Weekly Promo Autopilot

Reads marketing/social_calendar_30days.csv, selects the next post based on the
day of the month (1..30), writes a structured JSON payload to automation/last_dispatch.json,
and optionally POSTs it to any webhook (Make.com, Zapier, n8n, Buffer, or Telegram bot)
when PROMO_WEBHOOK_URL is set.
"""

import csv
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CALENDAR_CSV = BASE_DIR.parent / "marketing" / "social_calendar_30days.csv"
LAST_DISPATCH = BASE_DIR / "last_dispatch.json"


def load_calendar() -> list[dict]:
    with CALENDAR_CSV.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def select_post(rows: list[dict], day_override: int | None = None) -> dict:
    day_num = day_override or ((dt.datetime.now(dt.timezone.utc).day - 1) % len(rows)) + 1
    for row in rows:
        if int(row["day"]) == day_num:
            return row
    return rows[0]


def dispatch_webhook(webhook_url: str, payload: dict) -> int:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.status


def main() -> int:
    rows = load_calendar()
    day_arg = int(sys.argv[1]) if len(sys.argv) > 1 else None
    post = select_post(rows, day_arg)

    payload = {
        "brand": "Loop & Frame",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "day": int(post["day"]),
        "platform": post["platform"],
        "language": post["language"],
        "kit": post["kit"],
        "hook": post["hook"],
        "caption": post["caption"],
        "hashtags": post["hashtags"].strip(),
        "full_text": f"{post['hook']}\n\n{post['caption']}\n\n{post['utm_url']}\n\n{post['hashtags'].strip()}",
        "asset_file": f"marketing/{post['asset_file']}",
        "utm_url": post["utm_url"],
    }

    LAST_DISPATCH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Prepared Day {payload['day']} ({payload['platform']} / {payload['language']}): {payload['kit']}")

    webhook_url = os.environ.get("PROMO_WEBHOOK_URL", "").strip()
    if webhook_url:
        status = dispatch_webhook(webhook_url, payload)
        print(f"Dispatched to webhook (HTTP {status}).")
    else:
        print(f"Dry run complete (set PROMO_WEBHOOK_URL to auto-post). Saved payload to {LAST_DISPATCH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
