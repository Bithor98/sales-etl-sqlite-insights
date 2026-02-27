PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS dim_customer;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_date (
  date_id INTEGER PRIMARY KEY,
  date TEXT NOT NULL UNIQUE,
  year INTEGER NOT NULL,
  month INTEGER NOT NULL,
  day INTEGER NOT NULL,
  weekday INTEGER NOT NULL
);

CREATE TABLE dim_product (
  product_id INTEGER PRIMARY KEY,
  product_name TEXT NOT NULL,
  category TEXT NOT NULL,
  unit_cost REAL NOT NULL CHECK(unit_cost >= 0),
  unit_price REAL NOT NULL CHECK(unit_price >= 0)
);

CREATE TABLE dim_customer (
  customer_id INTEGER PRIMARY KEY,
  customer_segment TEXT NOT NULL,
  region TEXT NOT NULL
);

CREATE TABLE fact_sales (
  sale_id INTEGER PRIMARY KEY,
  sale_ts TEXT NOT NULL,
  date TEXT NOT NULL,
  product_id INTEGER NOT NULL,
  customer_id INTEGER NOT NULL,
  channel TEXT NOT NULL,
  payment_method TEXT NOT NULL,
  quantity INTEGER NOT NULL CHECK(quantity > 0),
  discount_pct REAL NOT NULL CHECK(discount_pct >= 0 AND discount_pct <= 0.8),
  gross_revenue REAL NOT NULL CHECK(gross_revenue >= 0),
  net_revenue REAL NOT NULL CHECK(net_revenue >= 0),
  cogs REAL NOT NULL CHECK(cogs >= 0),
  profit REAL NOT NULL,
  FOREIGN KEY(product_id) REFERENCES dim_product(product_id),
  FOREIGN KEY(customer_id) REFERENCES dim_customer(customer_id)
);

CREATE INDEX idx_sales_date ON fact_sales(date);
CREATE INDEX idx_sales_product ON fact_sales(product_id);
CREATE INDEX idx_sales_customer ON fact_sales(customer_id);