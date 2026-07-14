#!/usr/bin/env python3
"""
Scrape all reel URLs from a Facebook profile's Reels tab.

Install:
    pip install playwright
    playwright install chromium
python collect_reels.py "https://www.facebook.com/profile.php?id=61569814862651&sk=reels_tab" -o reel_urls.txt
First run will open a visible browser so you can log in (if needed).
Your session is saved to fb_session.json so you won't have to log in again.
"""

import re
import time
import json
import argparse
from playwright.sync_api import sync_playwright

REEL_URL_RE = re.compile(r"/reel/(\d+)")

def collect_reel_urls(profile_url, session_file="fb_session.json",
                       max_scrolls=100, scroll_pause=2.0, stall_limit=6):
    found = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # visible so you can log in first time
        try:
            context = browser.new_context(storage_state=session_file)
        except Exception:
            context = browser.new_context()  # no saved session yet

        page = context.new_page()
        page.goto(profile_url, wait_until="domcontentloaded")

        input("If you're not logged in, log in now in the opened browser window, "
              "then press Enter here to continue...")

        # Save session so next runs skip the login step
        context.storage_state(path=session_file)

        stall_count = 0
        last_count = 0

        for i in range(max_scrolls):
            # Grab all reel links currently in the DOM
            hrefs = page.eval_on_selector_all("a[href*='/reel/']",
                                               "els => els.map(e => e.href)")
            for h in hrefs:
                m = REEL_URL_RE.search(h)
                if m:
                    found.add(f"https://www.facebook.com/reel/{m.group(1)}")

            print(f"[scroll {i+1}] total unique reels found: {len(found)}")

            if len(found) == last_count:
                stall_count += 1
            else:
                stall_count = 0
            last_count = len(found)

            if stall_count >= stall_limit:
                print("No new reels after several scrolls — stopping.")
                break

            page.mouse.wheel(0, 4000)
            time.sleep(scroll_pause)

        browser.close()

    return sorted(found)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collect Facebook Reel URLs from a profile's reels tab")
    parser.add_argument("profile_url", help="e.g. https://www.facebook.com/profile.php?id=...&sk=reels_tab")
    parser.add_argument("-o", "--output", default="reel_urls.txt", help="File to save collected URLs")
    parser.add_argument("--session", default="fb_session.json", help="Session/cookie storage file")
    parser.add_argument("--max-scrolls", type=int, default=100)
    args = parser.parse_args()

    urls = collect_reel_urls(args.profile_url, session_file=args.session, max_scrolls=args.max_scrolls)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write("\n".join(urls))

    print(f"\nSaved {len(urls)} reel URLs to {args.output}")