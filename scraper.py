#!/usr/bin/env python3
"""
scraper.py
Simple news headlines scraper.
Edit URL to target the news page you want to scrape (example uses BBC).
"""

import requests
from bs4 import BeautifulSoup
import time
import sys
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

URL = "https://www.bbc.com/news"   # <- change this to the news page you want
OUTPUT_FILE = "headlines.txt"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}
TIMEOUT = 10
# A list of selectors to try — covers common headline tags/classes
SELECTORS = [
    "h1", "h2", "h3",
    ".gs-c-promo-heading__title",  # BBC
    ".headline",
    "a.storylink",                 # HackerNews style
    ".title"
]

def is_allowed(url):
    """Check robots.txt for permission to scrape the page."""
    parsed = urljoin(url, "/robots.txt")
    rp = RobotFileParser()
    rp.set_url(parsed)
    try:
        rp.read()
        return rp.can_fetch(HEADERS["User-Agent"], url)
    except Exception:
        # If robots.txt cannot be fetched, be conservative and return False
        return False

def fetch_html(url):
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    r.raise_for_status()
    return r.text

def parse_headlines(html):
    soup = BeautifulSoup(html, "html.parser")
    seen = set()
    headlines = []
    for sel in SELECTORS:
        for el in soup.select(sel):
            text = el.get_text(strip=True)
            if text and text not in seen:
                seen.add(text)
                headlines.append(text)
    return headlines

def save_headlines(headlines, filename=OUTPUT_FILE):
    with open(filename, "w", encoding="utf-8") as f:
        for i, h in enumerate(headlines, 1):
            f.write(f"{i}. {h}\n")

def main():
    print("Target URL:", URL)
    # Optional robots.txt check — recommended
    allowed = is_allowed(URL)
    if not allowed:
        print("⚠️ robots.txt blocks scraping this URL or couldn't be read. Stopping.")
        sys.exit(1)

    try:
        html = fetch_html(URL)
        headlines = parse_headlines(html)
        if not headlines:
            print("⚠️ No headlines found — try updating SELECTORS or target a different page.")
            sys.exit(1)
        save_headlines(headlines)
        print(f"✅ Saved {len(headlines)} headlines to '{OUTPUT_FILE}'")
    except requests.HTTPError as e:
        print("HTTP error:", e)
    except requests.RequestException as e:
        print("Request failed:", e)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
