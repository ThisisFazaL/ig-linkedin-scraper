## 🌟 Project Overview

This project is a Flask-based web application that automates the extraction of Instagram and LinkedIn profile links from company websites using web scraping techniques.

It is designed to help in lead generation, data enrichment, and automation workflows.

---
## 🎯 Use Case

- Automating lead enrichment for sales teams
- Extracting social media presence of companies
- Supporting marketing and outreach campaigns
- Useful for data analysts working with business datasets
---

## 📸 Preview

Upload a CSV → Get back a CSV with Instagram & LinkedIn URLs auto-filled.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Then open your browser at **http://127.0.0.1:5000**

---

## 📂 CSV Format

Your input CSV **must** have a column named `Websites` containing the URLs to scrape.

| Websites |
|----------|
| https://example.com |
| https://another-site.com |

The output CSV will include two additional columns:

| Websites | Instagram | LinkedIn |
|----------|-----------|----------|
| https://example.com | https://instagram.com/example | https://linkedin.com/company/example |

---

## 🗂 Project Structure

```
your-repo/
├── app.py               # Flask backend
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── .gitignore           # Files to exclude from Git
└── templates/
    └── index.html       # Frontend UI
```

---

## ⚙️ Notes

- The scraper looks for Instagram and LinkedIn links in the HTML `<a>` tags of each website.
- If a link is not found, the cell will show `Not Found`.
- If the website is unreachable or times out, it will show `Error`.
- `debug=True` is enabled by default — set it to `False` before deploying to production.

---

## 🛠 Built With

- [Flask](https://flask.palletsprojects.com/)
- [Pandas](https://pandas.pydata.org/)
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)
- [Requests](https://docs.python-requests.org/)

---

## 📄 License

MIT License — free to use and modify.
