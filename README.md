# CodeAlpha - Task 3: Python Task Automation Suite

An all-in-one Python automation toolkit implementing all three workflow automation scenarios: file organization, regex email extraction, and web title scraping.

## Included Automation Modules
1. **JPG File Organizer:** Scans a target directory using `os` and relocates all `.jpg` images into an `Organized_JPGs` folder via `shutil`.
2. **Email Extractor:** Uses Regular Expressions (`re`) to parse unstructured `.txt` files, deduplicate valid email addresses, and export them to `extracted_emails.txt`.
3. **Webpage Title Scraper:** Fetches HTML content from a target URL, extracts the `<title>` tag, and logs it to `scraped_title.txt`.

## Concepts Used
- `os` and `shutil` for file system automation
- `re` (Regular Expressions) for text and HTML parsing
- `urllib.request` for zero-dependency HTTP requests
- File I/O operations with UTF-8 encoding

## How to Run
```bash
git clone https://github.com/kenenisabebe15-sudo/CodeAlpha_TaskAutomation.git
cd CodeAlpha_TaskAutomation
python automation_suite.py
```

