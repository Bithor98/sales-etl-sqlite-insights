from __future__ import annotations
import sqlite3
from pathlib import Path
import pandas as pd

def init_db(db_path: str, schema_path: str) -> None:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as con:
        con.execute("PRAGMA journal_mode=WAL;")
        with open(schema_path, "r", encoding="utf-8") as f:
            con.executescript(f.read())
        con.commit()

def load_dimensions(db_path: str, dim_product_csv: str, dim_customer_csv: str) -> None:
    products = pd.read_csv(dim_product_csv)
    customers = pd.read_csv(dim_customer_csv)

    with sqlite3.connect(db_path) as con:
        products.to_sql("dim_product", con, if_exists="append", index=False)
        customers.to_sql("dim_customer", con, if_exists="append", index=False)
        con.commit()

def load_dates(db_path: str, sales_enriched_csv: str) -> None:
    df = pd.read_csv(sales_enriched_csv, usecols=["date"])
    dates = pd.to_datetime(df["date"], errors="coerce").dropna().drop_duplicates().sort_values()

    date_rows = []
    for i, d in enumerate(dates, start=1):
        date_rows.append({
            "date_id": i,
            "date": d.date().isoformat(),
            "year": d.year,
            "month": d.month,
            "day": d.day,
            "weekday": int(d.dayofweek)  # 0=Mon
        })

    with sqlite3.connect(db_path) as con:
        pd.DataFrame(date_rows).to_sql("dim_date", con, if_exists="append", index=False)
        con.commit()

def load_facts(db_path: str, sales_enriched_csv: str) -> None:
    facts = pd.read_csv(sales_enriched_csv)

    with sqlite3.connect(db_path) as con:
        facts.to_sql("fact_sales", con, if_exists="append", index=False)
        con.commit()