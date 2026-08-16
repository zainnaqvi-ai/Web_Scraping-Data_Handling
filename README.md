# Web Scraping & Data Handling Practice

A hands-on Python practice repository built while learning **Python for Everybody (PY4E)** by Dr. Charles Severance (Dr. Chuck), University of Michigan. This project applies core concepts from the course — HTTP requests, HTML parsing, and structured data handling (JSON/XML) — through small, focused scripts written independently as practice.

## Description

A collection of standalone Python scripts that scrape data from web pages and convert it between structured data formats. Each script isolates one concept (reading HTML, writing XML, parsing JSON, spoofing headers, crawling) so the underlying mechanics stay clear on their own.

## Features

- Fetch and parse HTML pages using `urllib` and `BeautifulSoup`
- Handle SSL context manually for scraping
- Extract structured data (e.g. heading tags) from scraped pages
- Convert scraped data into **XML** using `xml.etree.ElementTree`
- Convert scraped data into **JSON**
- Read back and parse both XML and JSON data files
- Scrape with a custom/spoofed User-Agent header
- Basic web crawler with local SQLite storage for visited links

## Tech Stack

- **Language:** Python 3.x
- **Libraries:**
  - `urllib.request`, `urllib.error` — HTTP requests
  - `ssl` — SSL context handling
  - `beautifulsoup4` (`bs4`) — HTML parsing
  - `xml.etree.ElementTree` — XML creation/parsing
  - `json` — JSON creation/parsing
  - `sqlite3` — local storage for the crawler
- **Environment:** Python virtual environment (`.venv`)
- **IDE:** PyCharm

## Requirements

- Python 3.8+
- pip

- `requirements.txt`:
> `urllib`, `ssl`, `xml.etree.ElementTree`, `json`, `sqlite3` are part of Python's standard library — no separate install needed.

## Installation

```bash
git clone https://github.com/zainnaqvi-ai/Web_Scraping-Data_Handling.git
cd Web_Scraping-Data_Handling

python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

pip install -r requirements.txt
```

## Usage

```bash
python html_scrap.py
python make_json.py
python make_xml.py
python read_json.py
python read_xml.py
python user_agent_scrap.py
python spider.py
```

> Update the `url` variable inside each script before running — it's left blank for practice purposes.

## Learning Source

Built while working through **[Python for Everybody](https://www.py4e.com/)** by **Dr. Charles Severance (Dr. Chuck)**, University of Michigan — specifically the modules on network programming, web scraping, and data handling (JSON/XML). Concepts were re-implemented independently as hands-on practice.

## Contributing

This is a personal learning repository, but suggestions and improvements are welcome via issues or pull requests.

## License

This project is licensed under the MIT License