"""
explore.py — Data Exploration Script
======================================
Run this BEFORE writing any pipeline code.
A data engineer always understands the source data first.

Run with:  python explore.py
"""

import pandas as pd

# ── Load all 5 files we care about ────────────────────────────────────────────
files = {
    "customers":    "data/raw/olist_customers_dataset.csv",
    "orders":       "data/raw/olist_orders_dataset.csv",
    "order_items":  "data/raw/olist_order_items_dataset.csv",
    "products":     "data/raw/olist_products_dataset.csv",
    "categories":   "data/raw/product_category_name_translation.csv",
}

dataframes = {}
for name, path in files.items():
    dataframes[name] = pd.read_csv(path)

# ── For each file, print a profile ────────────────────────────────────────────
for name, df in dataframes.items():
    print("\n" + "="*60)
    print(f"  FILE: {name}")
    print("="*60)

    print(f"\n>> Shape (rows, columns): {df.shape}")

    print(f"\n>> Column names & data types:")
    print(df.dtypes.to_string())

    print(f"\n>> First 2 rows:")
    print(df.head(2).to_string())

    print(f"\n>> Missing values per column:")
    nulls = df.isnull().sum()
    print(nulls[nulls > 0].to_string() if nulls.any() else "  (none)")
