"""
tests/test_transforms.py — Unit Tests for the Transform Layer
==============================================================
WHY UNIT TESTS FOR DATA PIPELINES?
  Your transform functions contain business logic — and business logic breaks.
  Unit tests let you change the code confidently (e.g., fix a calculation)
  without worrying you've broken something else.

  In a real DE team, tests run in CI/CD (GitHub Actions) on every commit.
  Having tests is the single biggest signal to hiring managers that you
  write production-quality code, not just scripts.

HOW TO RUN:
  pip install pytest
  pytest tests/ -v
"""

import pandas as pd
import pytest
from src.transform import build_dim_date, build_dim_customers, build_dim_products
from datetime import date


# ── dim_date tests ────────────────────────────────────────────────────────────

class TestBuildDimDate:

    def test_row_count_is_correct(self):
        """A range of 10 days should produce exactly 10 rows."""
        df = build_dim_date(date(2018, 1, 1), date(2018, 1, 10))
        assert len(df) == 10

    def test_date_id_format_is_YYYYMMDD(self):
        """date_id for Jan 15 2018 should be 20180115."""
        df = build_dim_date(date(2018, 1, 15), date(2018, 1, 15))
        assert df.iloc[0]["date_id"] == 20180115

    def test_weekend_flag(self):
        """Saturday and Sunday should have is_weekend = True."""
        # 2018-01-06 is a Saturday
        df = build_dim_date(date(2018, 1, 6), date(2018, 1, 7))
        assert all(df["is_weekend"] == True), "Both days should be weekend"

    def test_monday_is_not_weekend(self):
        """2018-01-08 is a Monday — is_weekend should be False."""
        df = build_dim_date(date(2018, 1, 8), date(2018, 1, 8))
        assert df.iloc[0]["is_weekend"] == False

    def test_quarter_assignment(self):
        """Jan-Mar = Q1, Apr-Jun = Q2, Jul-Sep = Q3, Oct-Dec = Q4."""
        df = build_dim_date(date(2018, 1, 1), date(2018, 12, 31))
        jan = df[df["month"] == 1].iloc[0]
        apr = df[df["month"] == 4].iloc[0]
        jul = df[df["month"] == 7].iloc[0]
        oct = df[df["month"] == 10].iloc[0]
        assert jan["quarter"] == 1
        assert apr["quarter"] == 2
        assert jul["quarter"] == 3
        assert oct["quarter"] == 4

    def test_date_id_is_unique(self):
        """Every date_id must be unique (it's our PK)."""
        df = build_dim_date(date(2018, 1, 1), date(2018, 12, 31))
        assert df["date_id"].nunique() == len(df)


# ── dim_customers tests ───────────────────────────────────────────────────────

class TestBuildDimCustomers:

    def _sample_df(self):
        return pd.DataFrame([
            {
                "customer_id": "abc123",
                "customer_unique_id": "unique001",
                "customer_zip_code_prefix": "12345",
                "customer_city": "São Paulo",
                "customer_state": "SP",
            },
            {
                "customer_id": "def456",
                "customer_unique_id": "unique002",
                "customer_zip_code_prefix": "98765",
                "customer_city": "Rio de Janeiro",
                "customer_state": "RJ",
            },
        ])

    def test_output_has_correct_columns(self):
        df = build_dim_customers(self._sample_df())
        expected = {"source_customer_id", "customer_unique_id", "city", "state", "zip_prefix"}
        assert set(df.columns) == expected

    def test_deduplication(self):
        """Duplicate source_customer_id rows should be dropped."""
        raw = self._sample_df()
        # Add a duplicate
        raw = pd.concat([raw, raw.iloc[[0]]], ignore_index=True)
        df = build_dim_customers(raw)
        assert df["source_customer_id"].nunique() == len(df)


# ── dim_products tests ────────────────────────────────────────────────────────

class TestBuildDimProducts:

    def test_english_category_is_used_when_available(self):
        products = pd.DataFrame([{
            "product_id": "p1",
            "product_category_name": "beleza_saude",
            "product_weight_g": "200",
            "product_length_cm": "10",
            "product_height_cm": "5",
            "product_width_cm": "10",
        }])
        translations = pd.DataFrame([{
            "product_category_name": "beleza_saude",
            "product_category_name_english": "health_beauty",
        }])
        df = build_dim_products(products, translations)
        assert df.iloc[0]["category"] == "health_beauty"

    def test_fallback_to_portuguese_when_no_translation(self):
        products = pd.DataFrame([{
            "product_id": "p2",
            "product_category_name": "some_unknown_category",
            "product_weight_g": None,
            "product_length_cm": None,
            "product_height_cm": None,
            "product_width_cm": None,
        }])
        translations = pd.DataFrame(columns=["product_category_name", "product_category_name_english"])
        df = build_dim_products(products, translations)
        # Should fall back to Portuguese name when no translation exists
        assert df.iloc[0]["category"] == "some_unknown_category"
