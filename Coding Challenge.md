# Coding Challenge - Grades Scraper

Welcome to the Coding Challenge! The goal of this task is to demonstrate your skills in web scraping, handling sessions/login processes, and structured data processing.

**⏰ Deadline: August 13, 2025 at 4:00 PM**

## 🎯 Goal

Create a script that:

1. logs into a demo website,
2. navigates to the grades overview,
3. extracts the grade table and
4. saves or outputs the result in a structured format (e.g., JSON or CSV).

---

## 🛠️ Requirements

- Programming language: Free choice (make a sensible decision and justify it)
- Allowed libraries: All freely available libraries/frameworks
- Project structure: Clean, clearly structured with meaningful README

---

## 👨‍💻 Access Data (Demo)

- Login URL: `https://demo-login.uninow.io/`
- Access credentials on the website

---

## 📋 Functional Requirements

The script should:

- perform the "simple login"
- Access the grades page (e.g., navigate via button)
- Extract the data from the table:
- Output the result as:
  - JSON file or CSV file
  - or console output

Optional:

- Scrape the overall statistics like average grade and output them meaningfully
- Interactive CLI mode for format selection (arguments)

## 🧪 Sample Output (JSON)

```json
[
  {
    "Kurs": "Mathematik",
    "Note": 1.3,
    "Status": "Bestanden"
  },
  {
    "Kurs": "Physik",
    "Note": 2.0,
    "Status": "Bestanden"
  }
]
```

---

## 📁 Sample Project Structure

```
grade-scraper/
├── main.py
├── README.md
├── requirements.txt
├── output/
│   └── grades.json (or .csv)
├── .env (optional for login data)
```

---


1. Create virtual environment (optional):

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run script:

   ```bash
   python main.py
   ```

   Optional argument:

   ```bash
   python main.py --format csv
   ```

---

## 🔍 Notes

- If JavaScript is needed: Use headless browsers like Selenium or Playwright.
- Don't hardcode all selectors! -> Work dynamically and stable with config files.
- Optional: Read login data from .env file 

---

## ✅ Submission Checklist

- [ ] Working code with detailed README
- [ ] Clear, well-structured project organization
- [ ] All functional requirements fulfilled
- [ ] output.json or output.csv available
- [ ] Justification of technology/language choice in README
- [ ] Explanation of important assumptions and design decisions
- [ ] Optional features documented

---

## 📩 Submission Format

- ZIP file for example from a Git repository 


---

## 👋 Good luck!

If you have questions, feel free to reach out – have fun with the challenge! 🚀
