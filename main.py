from __future__ import annotations
from src.utils import ensure_dirs, now_iso, write_json
from src.extract import generate_sales_csv, generate_dimensions
from src.transform import transform_sales
from src.load import init_db, load_dimensions, load_dates, load_facts
from src.insights import run_queries_to_markdown

DB_PATH = "data/sales_warehouse.sqlite"
SCHEMA_PATH = "sql/schema.sql"
QUERIES_PATH = "sql/queries.sql"

def main() -> None:
    ensure_dirs("data/raw", "data/processed", "reports", "sql", "src")

    # 1) Extract (generate)
    sales_raw = generate_sales_csv(out_path="data/raw/sales_raw.csv", days=90)
    dims = generate_dimensions(out_dir="data/raw")

    # 2) Transform
    sales_enriched = transform_sales(
        sales_csv=sales_raw,
        dim_product_csv=dims["dim_product"],
        out_path="data/processed/sales_enriched.csv"
    )

    # 3) Load
    init_db(DB_PATH, SCHEMA_PATH)
    load_dimensions(DB_PATH, dims["dim_product"], dims["dim_customer"])
    load_dates(DB_PATH, sales_enriched)
    load_facts(DB_PATH, sales_enriched)

    # 4) Insights report
    report_path = run_queries_to_markdown(DB_PATH, QUERIES_PATH, out_md="reports/insights.md")

    # Metadata (para dejarlo profesional)
    write_json("reports/run_metadata.json", {
        "run_at": now_iso(),
        "db_path": DB_PATH,
        "sales_raw": sales_raw,
        "sales_enriched": sales_enriched,
        "report": report_path
    })

    print("✅ Pipeline completed.")
    print(f"📦 SQLite DB: {DB_PATH}")
    print(f"🧾 Report: {report_path}")
    print("🧩 Metadata: reports/run_metadata.json")

if __name__ == "__main__":
    main()