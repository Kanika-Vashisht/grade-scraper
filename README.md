### Grades Scraper

Scrapes grades from the UniNow demo site: logs in (simple or OTP), navigates to the grades page, parses the table, prints basic stats and table content on console, and saves results to JSON or CSV.

### Why Python
- Python + `requests` + `BeautifulSoup` are lightweight and fast for static HTML scraping
- The demo site renders the grades table server‑side, so a headless browser is not required

### Requirements
- Python 3.10+ recommended
- Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage
- JSON (default):
```bash
python main.py
```
- CSV:
```bash
python main.py --format csv
```
- Custom output directory (defaults to `output`):
```bash
python main.py --format json --output output
```

### What it does (high level)
1. Loads `https://demo-login.uninow.io/`
2. Detects the login option via links (simple vs OTP)
3. Opens the login page and locates the form fields (`username`, `password`, (or) `totp`)
4. Submits the form to its `action` URL and follows the session
5. Navigates to the grades page (`grades.html`)
6. Prints simple statistics and table content in console 
7. Writes the data to `output/output.json` or `output/output.csv`

### CLI Options
- `--format`: `json` (default) or `csv`
- `--output`: output directory (default: `output`)

### Output examples
- JSON (`output/output.json`):
```json
[
  {
    "Titel": "Mathematik I",
    "Modul": "MAT101",
    "Semester": "WS 2024/25",
    "Datum": "15.02.2025",
    "Note": "1.7",
    "Credits": "6",
    "Status": "Bestanden",
    "Prüfer": "Prof. Dr. Schmidt"
  }
]
```
- CSV (`output/output.csv`): contains the same fields as columns.

### Project structure
```
grade_score_webScraping
|---main.py
|---reqirements.txt
|---README.md
|---Coding Challenege.md
|---output
    |---output.json
    |---output.csv
```

### Notes and assumptions
- The demo site’s grades table is present in the HTML, so `requests` + `BeautifulSoup` is sufficient
- If the site structure changes, update selectors/paths in `main.py`