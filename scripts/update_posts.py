"""Refresh the "Latest posts" block in README.md from the blog's RSS feed.

Standard library only. If the feed can't be fetched or parsed, the README is
left untouched, so a bad night never blanks the section.

    python scripts/update_posts.py [--feed URL] [--count N]
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- BLOG-POSTS:START -->", "<!-- BLOG-POSTS:END -->"


def shorten(text: str, limit: int = 140) -> str:
    text = re.sub(r"<[^>]+>", "", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:.")
    return cut + "…"


def md_escape(text: str) -> str:
    return re.sub(r"([\[\]\*_`|<>])", r"\\\1", text)


def fetch(feed: str) -> bytes:
    req = urllib.request.Request(feed, headers={"User-Agent": "profile-readme-updater/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def build(xml: bytes, count: int) -> str:
    root = ET.fromstring(xml)
    rows, seen = [], set()
    for item in root.iter("item"):
        link = (item.findtext("link") or "").strip()
        title = (item.findtext("title") or "").strip()
        # only long-form posts, not the daily news digest
        if "/blog/" not in link or not title or link in seen:
            continue
        seen.add(link)
        desc = shorten(item.findtext("description") or "")
        line = f"- **[{md_escape(title)}]({link})**"
        if desc:
            line += f"<br><sub>{md_escape(desc)}</sub>"
        rows.append(line)
        if len(rows) == count:
            break
    if not rows:
        raise ValueError("feed had no /blog/ items")
    return "\n".join(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed", default="https://janmejai.in/rss.xml")
    ap.add_argument("--count", type=int, default=5)
    args = ap.parse_args()

    try:
        block = build(fetch(args.feed), args.count)
    except Exception as e:  # noqa: BLE001 - never break the README on a feed hiccup
        print(f"skipping update: {e}", file=sys.stderr)
        return 0

    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        print("markers not found in README.md", file=sys.stderr)
        return 1
    new = pattern.sub(f"{START}\n{block}\n{END}", text)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("no change")
    return 0


if __name__ == "__main__":
    sys.exit(main())
