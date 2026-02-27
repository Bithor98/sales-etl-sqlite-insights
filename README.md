# 🧩 Sales ETL Pipeline with SQLite & Automated Insights

This project implements a **complete end-to-end data pipeline** (ETL: Extract → Transform → Load) using **Python, Pandas and SQLite**, designed to simulate a **realistic data engineering / analytics workflow**.

The pipeline generates **synthetic but realistic sales data**, transforms it into analytical metrics, loads it into a **dimensional data warehouse (star schema)** and automatically produces **SQL-driven insights reports**.

> 🎯 The goal of this project is to demonstrate practical skills in **data pipelines, data modeling, SQL analytics and automation**, aligned with a **Junior Data Analyst / Data Engineer profile**.

---

## 🚀 What We Wanted to Achieve

- Build a **realistic ETL pipeline** from scratch  
- Apply **data cleaning and transformation logic**
- Design and load a **star schema** into SQLite
- Run **analytical SQL queries** on top of the warehouse
- Generate **automated insights** in a reproducible way
- Show **clean project structure and documentation**
- Demonstrate **responsible use of AI as a productivity tool**

---

## 🛠️ Tech Stack & Tools Used

- **Python 3**
- **Pandas** → data manipulation & transformations
- **SQLite** → lightweight analytical data warehouse
- **SQL** → analytical queries & KPIs
- **Markdown** → automated reporting
- **Git & GitHub** → version control

### 🤖 Use of Artificial Intelligence
AI tools were used as a **support assistant** to:
- Validate architecture decisions  
- Improve code structure and readability  
- Refine SQL queries and documentation  

All **logic, validation and final decisions** were reviewed and understood by the developer.  
AI was used as a **productivity accelerator**, not as a black box.

---

## 📂 Project Structure

```
project-5-sales-etl/
├─ data/
│ ├─ raw/ # Generated raw data
│ └─ processed/ # Clean & enriched datasets
├─ reports/
│ ├─ insights.md # Automated SQL insights report
│ └─ run_metadata.json
├─ sql/
│ ├─ schema.sql # Star schema definition
│ └─ queries.sql # Analytical SQL queries
├─ src/
│ ├─ extract.py # Synthetic data generation
│ ├─ transform.py # Cleaning & transformations
│ ├─ load.py # Load into SQLite
│ ├─ insights.py # SQL → Markdown report
│ └─ utils.py
├─ main.py # Pipeline orchestrator
├─ requirements.txt
└─ README.md
```

---

## 🔄 Pipeline Overview (ETL)

### 1️⃣ Extract
- Generates **synthetic sales data** (90 days)
- Creates product and customer dimensions
- Data is realistic (channels, discounts, quantities, regions…)

### 2️⃣ Transform
- Type casting and validation
- Null handling and data quality checks
- Business metrics:
  - Gross revenue  
  - Net revenue  
  - Cost of goods sold (COGS)  
  - Profit  

### 3️⃣ Load
- Loads data into **SQLite**
- Implements a **star schema**:
  - `fact_sales`
  - `dim_product`
  - `dim_customer`
  - `dim_date`
- Indexed for analytical queries

### 4️⃣ Analyze & Report
- Runs SQL queries for:
  - Global KPIs
  - Top products
  - Revenue by channel
  - Daily trends
  - Profit by region
- Automatically exports results to **Markdown**

---

## ⭐ Data Model (Star Schema)

**Fact Table**
- `fact_sales`
  - Quantities, revenues, costs, profit
  - Foreign keys to all dimensions

**Dimensions**
- `dim_product` → product & category data
- `dim_customer` → segment & region
- `dim_date` → calendar breakdown

This structure is commonly used in **BI, analytics and data engineering environments**.

---

## 📊 Outputs Generated

After running the pipeline:

- 📦 `data/sales_warehouse.sqlite`  
  → Analytical SQLite data warehouse

- 📄 `reports/insights.md`  
  → Automatically generated SQL insights report

- 🧾 `reports/run_metadata.json`  
  → Execution metadata (timestamps, paths)

---

## ▶️ How to Run the Project

```bash
# python -m venv .venv

# Windows
# .venv\Scripts\activate

#pip install -r requirements.txt
#python main.py

