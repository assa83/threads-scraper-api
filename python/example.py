"""Threads posts to CSV: by keyword (search) or by account (posts). Add --only-new to get just the posts since the last run.

Usage: python example.py search "coffee" --max 100
       python example.py posts zuck --max 50
"""
import argparse
import csv
import datetime
import os
import sys

from apify_client import ApifyClient

ACTOR = "lagenuina_agency/threads-scraper"
TOKEN = os.environ.get("APIFY_TOKEN")
if not TOKEN:
    sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["search", "posts"], help="search = keywords, posts = accounts")
    p.add_argument("terms", nargs="+", help="keywords/hashtags or usernames (without @)")
    p.add_argument("--max", type=int, default=50, help="max posts per keyword/account")
    p.add_argument("--only-new", action="store_true", help="monitor mode: skip posts returned by earlier runs")
    a = p.parse_args()

    run_input = {"mode": a.mode, "maxPosts": a.max, "onlyNew": a.only_new}
    run_input["keywords" if a.mode == "search" else "usernames"] = a.terms
    client = ApifyClient(TOKEN)
    run = client.actor(ACTOR).call(run_input=run_input)
    items = [it for it in client.dataset(run["defaultDatasetId"]).iterate_items() if not it.get("error")]

    name = f"threads_{datetime.date.today().isoformat()}.csv"
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["createdAt", "username", "likeCount", "replyCount", "repostCount", "url", "text"])
        for it in items:
            w.writerow([it.get("createdAt"), it.get("username"), it.get("likeCount"), it.get("replyCount"),
                        it.get("repostCount"), it.get("url"), it.get("text")])
    print(f"{len(items)} posts -> {name}")


if __name__ == "__main__":
    main()
