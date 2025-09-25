# 📰 News Headlines Web Scraper

## Objective
Scrape top headlines from a public news website (BBC in this case) using Python.

## Tools
- Python
- Requests
- BeautifulSoup

## How it Works
1. Sends an HTTP GET request to the target website.
2. Parses the HTML using BeautifulSoup.
3. Extracts text from `<h2>` and other selectors.
4. Saves them into `headlines.txt`.

## Files
- `scraper.py` → Python script
- `headlines.txt` → Scraped headlines
- `README.md` → Project documentation

## Run the Project
```bash
pip install requests beautifulsoup4
python scraper.py
