from __future__ import annotations
import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd

RANDOM_SEED = 42

PRODUCTS = [
    ("Hoodie Oversize", "Apparel", 18.0, 39.99),
    ("T-Shirt Premium", "Apparel", 7.5, 19.99),
    ("Poster 3D A2", "Merch", 6.0, 24.99),
    ("Poster 3D A3", "Merch", 4.0, 18.99),
    ("Sticker Pack", "Merch", 0.8, 5.99),
    ("Mug Anime", "Merch", 2.2, 12.99),
    ("Cap Street", "Apparel", 5.0, 16.99),
    ("Phone Case", "Accessories", 2.5, 14.99),
    ("Gym Bottle", "Accessories", 3.0, 15.99),
    ("Tote Bag", "Accessories", 2.0, 11.99),
]

REGIONS = ["Madrid", "Cataluña", "Valencia", "Andalucía", "Galicia", "País Vasco", "Castilla y León"]
SEGMENTS = ["Consumer", "Enthusiast", "Collector", "Bulk Buyer"]
CHANNELS = ["Shopify", "Vinted", "Etsy", "Instagram DM"]
PAYMENTS = ["Card", "PayPal", "Bizum", "Apple Pay"]

def generate_sales_csv(
    out_path: str = "data/raw/sales_raw.csv",
    days: int = 90,
    rows_per_day_range: tuple[int, int] = (15, 60),
) -> str:
    random.seed(RANDOM_SEED)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)

    start = datetime.now() - timedelta(days=days)
    records: list[dict] = []
    sale_id = 1

    for d in range(days):
        day = start + timedelta(days=d)
        rows = random.randint(*rows_per_day_range)

        for _ in range(rows):
            product_id = random.randint(1, len(PRODUCTS))
            customer_id = random.randint(1, 250)
            channel = random.choices(CHANNELS, weights=[0.5, 0.25, 0.15, 0.1])[0]
            payment = random.choices(PAYMENTS, weights=[0.55, 0.25, 0.15, 0.05])[0]

            # cantidad y descuento realistas
            qty = random.choices([1, 2, 3, 4, 5], weights=[0.55, 0.25, 0.1, 0.06, 0.04])[0]
            discount = round(random.choice([0.0, 0.05, 0.1, 0.15, 0.2]), 2)

            # timestamp dentro del día
            sale_ts = day.replace(hour=random.randint(9, 22), minute=random.randint(0, 59), second=random.randint(0, 59))

            records.append({
                "sale_id": sale_id,
                "sale_ts": sale_ts.isoformat(timespec="seconds"),
                "product_id": product_id,
                "customer_id": customer_id,
                "channel": channel,
                "payment_method": payment,
                "quantity": qty,
                "discount_pct": discount
            })
            sale_id += 1

    df = pd.DataFrame(records)
    df.to_csv(out_path, index=False, encoding="utf-8")
    return out_path

def generate_dimensions(out_dir: str = "data/raw") -> dict[str, str]:
    Path(out_dir).mkdir(parents=True, exist_ok=True)

    # dim_product
    prod_rows = []
    for i, (name, cat, cost, price) in enumerate(PRODUCTS, start=1):
        prod_rows.append({
            "product_id": i,
            "product_name": name,
            "category": cat,
            "unit_cost": cost,
            "unit_price": price
        })
    pd.DataFrame(prod_rows).to_csv(f"{out_dir}/dim_product.csv", index=False, encoding="utf-8")

    # dim_customer
    random.seed(RANDOM_SEED)
    cust_rows = []
    for cid in range(1, 251):
        cust_rows.append({
            "customer_id": cid,
            "customer_segment": random.choice(SEGMENTS),
            "region": random.choice(REGIONS)
        })
    pd.DataFrame(cust_rows).to_csv(f"{out_dir}/dim_customer.csv", index=False, encoding="utf-8")

    return {
        "dim_product": f"{out_dir}/dim_product.csv",
        "dim_customer": f"{out_dir}/dim_customer.csv",
    }