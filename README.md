# Python & Data Engineering Foundations

A hands-on learning repository built alongside my **PCEP (Certified Entry-Level Python Programmer)** studies. Each script is designed as a standalone executable module demonstrating core Python concepts applied to real-world data tasks.

# `yahoo_finance.py` — Barebones ETL Pipeline
Rather than limiting practice to basic IDLE exercises, this project mirrors a real development workflow:
* **Environment Management:** Isolated dependencies using a Python virtual environment (`venv`) and `pip`.
* **Data Ingestion:** Fetches live market metrics (current price, previous close, market state) via the `yfinance` API.
* **Precision & File I/O:** Uses Python's `decimal` module for accurate financial rounding and exports structured outputs using native file-handling methods—building foundational data-engineering skills before introducing higher-level abstractions.

