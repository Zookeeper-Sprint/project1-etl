# 🛒 GrowCart ETL Pipeline — Project 1

A **production-grade ETL pipeline** built with Python, DuckDB, and Pydantic — based on the real-world [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

## 📌 What This Project Does

Takes raw transactional e-commerce data → validates it → reshapes it into a **Star Schema** analytical database → answers real business questions with SQL.

```
Raw CSV Files  →  Pydantic Validation  →  DuckDB Star Schema  →  Business Analytics
```

## 🏗️ Architecture

```
project1_etl/
├── data/
│   ├── raw/              ← Download Kaggle CSVs here (not committed)
│   └── warehouse/        ← DuckDB .duckdb file is generated here
├── src/
│   ├── extract.py        ← Reads CSVs + Pydantic validation + rejection log
│   ├── transform.py      ← Builds Star Schema (dim + fact tables)
│   ├── load.py           ← Writes to DuckDB (idempotent)
│   ├── quality.py        ← 11 SQL data quality assertions
│   ├── analytics.py      ← 3 business queries with window functions
│   └── pipeline.py       ← Orchestrator (ties all steps together)
├── run.py                ← Entry point: `python run.py`
├── requirements.txt
└── .gitignore
```

## 🧰 Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.9+** | Core ETL logic |
| **DuckDB** | In-process OLAP database |
| **Pydantic v2** | Data validation & schema contracts |
| **Pandas** | Data transformation |
| **Rich** | Beautiful terminal output |

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/project1_etl.git
cd project1_etl
```

### 2. Set up Python environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Download the dataset
Go to [Kaggle Olist Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and download the CSVs into `data/raw/`.

Required files:
- `olist_customers_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_products_dataset.csv`
- `olist_order_payments_dataset.csv`
- `product_category_name_translation.csv`

### 4. Run the pipeline
```bash
python run.py
```

## 📊 Business Questions Answered

| # | Question | SQL Concept |
|---|----------|-------------|
| 1 | Revenue per product category per month | `GROUP BY`, `DATE_TRUNC` |
| 2 | Top 10 customers by Lifetime Value (LTV) | `SUM() OVER (PARTITION BY)` |
| 3 | Month-over-month revenue growth rate | `LAG()`, CTEs |

## 📚 Key Concepts Learned

- **Pydantic data contracts** — Row-level validation at ingestion boundary
- **Star Schema / Kimball Modeling** — Dimension + Fact table design
- **Idempotent loads** — Safe to re-run without duplicating data
- **DuckDB (column-store OLAP)** — Modern alternative to SQLite for analytics
- **SQL Window Functions** — `LAG()`, `RANK()`, `SUM() OVER ()`
- **Data Quality as Code** — SQL assertions to enforce data trust

## 🤝 Collaborating

This project is open for collaboration. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

> **Part of a 5-project Data Engineering learning series.** Each project builds on the last to cover the full modern DE stack.
