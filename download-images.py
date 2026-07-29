#!/usr/bin/env python3
"""
Run this script once on your Mac to download all blog images from WordPress.
Uses curl for reliable timeouts and SSL handling.

Usage:
  cd /path/to/codata_website/blog
  python3 download-images.py
"""

import urllib.parse
import os
import sys
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(SCRIPT_DIR, 'images')

os.makedirs(IMAGES_DIR, exist_ok=True)

URL_LIST = os.path.join(SCRIPT_DIR, 'wp_image_urls.txt')
if not os.path.exists(URL_LIST):
    print(f"ERROR: {URL_LIST} not found.")
    sys.exit(1)

with open(URL_LIST) as f:
    all_urls = sorted(set(l.strip() for l in f if l.strip()))

print(f"Found {len(all_urls)} images to download")

ok, fail, skip = 0, 0, 0

for i, url in enumerate(all_urls):
    parsed = urllib.parse.urlparse(url)
    local_name = parsed.path.lstrip('/').replace('/', '__').split('?')[0]
    if not local_name:
        continue

    local_path = os.path.join(IMAGES_DIR, local_name)

    if os.path.exists(local_path) and os.path.getsize(local_path) > 0:
        skip += 1
        continue

    result = subprocess.run(
        ['curl', '-sS', '-L', '--max-time', '10', '--connect-timeout', '5',
         '-k',  # skip SSL cert check (safe for image downloads)
         '-o', local_path, url],
        capture_output=True
    )

    if result.returncode == 0 and os.path.exists(local_path) and os.path.getsize(local_path) > 0:
        ok += 1
    else:
        # Clean up empty file if curl created one
        if os.path.exists(local_path) and os.path.getsize(local_path) == 0:
            os.remove(local_path)
        fail += 1
        if fail <= 10:
            print(f"  FAIL: {url[:80]}")

    if (i + 1) % 50 == 0:
        print(f"  [{i+1}/{len(all_urls)}] {ok} downloaded, {fail} failed, {skip} skipped")

print(f"\nDone! {ok} downloaded, {fail} failed, {skip} already existed.")
if fail > 0:
    print(f"Note: {fail} images couldn't be fetched (likely deleted from WordPress).")
