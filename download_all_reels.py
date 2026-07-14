#!/usr/bin/env python3
"""
Download every reel URL listed in reel_urls.txt, one after another.
python download_all_reels.py reel_urls.txt -o D:\Work\Ranjit\FaceboodDownloader\Download --delay 5
Reuses the same download logic as download_reel.py.
"""

import os
import time
import argparse
import yt_dlp

def download_facebook_reel(url, output_dir="."):
    os.makedirs(output_dir, exist_ok=True)
    ydl_opts = {
        "outtmpl": os.path.join(output_dir, "%(id)s.%(ext)s"),
        "format": "best",
        "quiet": False,
        "noplaylist": True,
        "restrictfilenames": True,
        "windowsfilenames": True,
        "trim_file_name": 150,
        "ignoreerrors": True,   # don't crash the whole batch on one bad reel
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch-download Facebook reels from a URL list")
    parser.add_argument("url_file", help="Text file with one reel URL per line")
    parser.add_argument("-o", "--output-dir", default="downloads")
    parser.add_argument("--delay", type=float, default=5.0,
                         help="Seconds to wait between downloads (avoid rate limiting)")
    args = parser.parse_args()

    with open(args.url_file, encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    print(f"Found {len(urls)} URLs to download.")

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Downloading {url}")
        try:
            download_facebook_reel(url, args.output_dir)
        except Exception as e:
            print(f"  Failed: {e}")
        if i < len(urls):
            time.sleep(args.delay)

    print("\nDone.")