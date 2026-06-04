# 🕸️ Live Web Scraper ETL Pipeline

An end-to-end Python ETL pipeline that scrapes live e-commerce data using BeautifulSoup, sanitizes pricing formats via Pandas and Regex, and executes idempotent SQLite ingestion.

## 🏗️ Architecture Overview

This engine is designed to breach a live web target, extract unstructured HTML elements, sanitize international characters, and lock the data into a relational database.

* **Extract:** Network ingestion layer utilizing `requests` and `BeautifulSoup4` to parse raw HTML DOM structures and extract targeted product nodes.
* **Transform:** Pandas-driven sanitization layer that utilizes Regular Expressions (Regex) to strip international currency symbols, ghost characters, and coerce text into pure numeric floats.
* **Load:** Executes idempotent `UPSERT` SQL queries into a SQLite vault to prevent data duplication upon repeated pipeline executions.

## 📁 Project Structure

* `config.py` - Centralized vault for target URLs and database configurations.
* `extract.py` - The HTML parser and DOM traversal engine.
* `transform.py` - Pandas and Regex data sanitization layer.
* `load.py` - Database connection and secure SQL execution.
* `main.py` - The pipeline orchestrator.

## 🚀 Quick Start

**1. Clone and enter the repository:**
```bash
git clone [https://github.com/VINAMRA16/beautifulsoup_sqlite_pipeline.git](https://github.com/VINAMRA16/beautifulsoup_sqlite_pipeline.git)
cd beautifulsoup_sqlite_pipeline