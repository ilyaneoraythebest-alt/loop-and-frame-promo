#!/usr/bin/env python3
"""Sends the next post of marketing/social_calendar_30days.csv to a webhook.

The calendar is a queue: every run day (Sunday, Tuesday, Thursday) takes the next post, so all
30 posts go out in order, over about ten weeks. Days off are skipped and nothing is lost.

    python3 automation/weekly_promo_autopilot.py              # today's post
    python3 automation/weekly_promo_autopilot.py --post 7     # a chosen post
    python3 automation/weekly_promo_autopilot.py --plan       # the full plan with dates

Environment: PROMO_WEBHOOK_URL (secret; without it nothing is sent), PROMO_START_DATE (YYYY-MM-DD),
PROMO_ASSET_BASE (where pins/ and reels/ are served; the default is the published site, because
GitHub's raw address sends videos without a video type and some services refuse them).
"""
import argparse
import csv
import datetime as dt
import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = (os.environ.get("PROMO_ASSET_BASE") or "https://ilyaneoraythebest-alt.github.io/loop-and-frame-promo/promo").rstrip("/")
RUN_DAYS = {6, 1, 3}  # Sunday, Tuesday, Thursday
DAYS_OFF = {"2027-04-22", "2027-04-27", "2027-06-10", "2027-10-03", "2027-10-10",
            "2028-04-11", "2028-04-16", "2028-05-30", "2028-09-21", "2028-10-05", "2028-10-12"}


def rows():
    with (ROOT / "marketing" / "social_calendar_30days.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def is_run_day(d):
    return d.weekday() in RUN_DAYS and d.isoformat() not in DAYS_OFF


def plan(start, n):
    out, d = [], start
    while len(out) < n:
        if is_run_day(d):
            out.append(d)
        d += dt.timedelta(days=1)
    return out


def payload(p):
    url = f"{BASE}/{p['asset_file']}"
    return {"brand": "Loop & Frame", "post": int(p["day"]), "platform": p["platform"], "language": p["language"], "kit": p["kit"],
            "hook": p["hook"], "caption": p["caption"], "hashtags": p["hashtags"], "utm_url": p["utm_url"],
            "asset_url": url, "asset_type": "video" if url.endswith(".mp4") else "image",
            "full_text": f"{p['hook']}\n\n{p['caption']}\n\n{p['utm_url']}\n\n{p['hashtags']}"}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--post", type=int)
    a.add_argument("--plan", action="store_true")
    a = a.parse_args()
    posts = rows()
    days = plan(dt.date.fromisoformat(os.environ.get("PROMO_START_DATE") or "2027-01-03"), len(posts))
    if a.plan:
        for d, p in zip(days, posts):
            print(d, p["day"].rjust(2), p["platform"].ljust(14), p["language"], p["hook"])
        return 0
    today = dt.datetime.now(dt.timezone.utc).date()
    if a.post:
        if not 1 <= a.post <= len(posts):
            raise SystemExit(f"--post must be between 1 and {len(posts)}")
        p = posts[a.post - 1]
    elif today in days:
        p = posts[days.index(today)]
    else:
        print("No post is planned for", today)
        return 0
    data = payload(p)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    hook = os.environ.get("PROMO_WEBHOOK_URL", "").strip()
    if not hook:
        print("Dry run: PROMO_WEBHOOK_URL is not set, nothing was sent.")
        return 0
    req = urllib.request.Request(hook, data=json.dumps(data, ensure_ascii=False).encode(), headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        print("Sent, HTTP", r.status)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
