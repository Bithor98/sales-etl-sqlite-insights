from __future__ import annotations
import pandas as pd
from pathlib import Path

def transform_sales(
    sales_csv: str,
    dim_product_csv: str,
    out_path: str = "data/processed/sales_enriched.csv"
) -> str:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)

    sales = pd.read_csv(sales_csv)
    products = pd.read_csv(dim_product_csv)

    # basic validation / types
    sales["sale_ts"] = pd.to_datetime(sales["sale_ts"], errors="coerce")
    sales = sales.dropna(subset=["sale_ts"])
    sales["date"] = sales["sale_ts"].dt.date.astype(str)

    # join para calcular métricas
    df = sales.merge(products, on="product_id", how="left")

    # si algún producto no existe -> se elimina (data quality)
    df = df.dropna(subset=["unit_cost", "unit_price"])

    df["quantity"] = df["quantity"].astype(int).clip(lower=1)
    df["discount_pct"] = df["discount_pct"].astype(float).clip(lower=0, upper=0.8)

    df["gross_revenue"] = (df["unit_price"] * df["quantity"]).round(2)
    df["net_revenue"] = (df["gross_revenue"] * (1.0 - df["discount_pct"])).round(2)
    df["cogs"] = (df["unit_cost"] * df["quantity"]).round(2)
    df["profit"] = (df["net_revenue"] - df["cogs"]).round(2)

    # columnas ordenadas
    cols = [
        "sale_id","sale_ts","date",
        "product_id","customer_id",
        "channel","payment_method",
        "quantity","discount_pct",
        "gross_revenue","net_revenue","cogs","profit"
    ]
    df = df[cols].sort_values(["sale_ts", "sale_id"])

    df.to_csv(out_path, index=False, encoding="utf-8")
    return out_path