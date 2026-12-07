# Retail Profitability & Sales Analytics

An end-to-end retail analytics project focused on analyzing sales performance, profitability, discount behavior, product categories, and regional business outcomes using Python, SQL, PostgreSQL, and Power BI.

## Project Overview

This project transforms retail sales data into actionable business insights through data cleaning, exploratory analysis, SQL-based business queries, and interactive dashboard reporting.

The objective is to understand what drives sales and profitability, identify loss-making product segments and regions, and support data-driven business decisions.

## Business Questions

- Which product categories and sub-categories generate the highest profit?
- Which products and regions contribute to losses?
- How do discount levels relate to profitability?
- Which regions demonstrate weaker profit margins?
- How does sales performance differ across product categories?
- Where should business stakeholders investigate pricing and discount strategies?

## Tech Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL |
| Query Language | SQL |
| Dashboarding | Power BI |
| Development | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## Project Workflow

1. **Data Preparation** – Inspected dataset structure, assessed data quality, identified duplicate records, and prepared data for analysis.
2. **Exploratory Data Analysis** – Investigated sales, profit, discounts, categories, sub-categories, and geographic patterns.
3. **SQL Analytics** – Developed SQL queries for business analysis, profitability investigation, and data-quality checks.
4. **Dashboard Development** – Created interactive Power BI views for executive performance, discount analysis, and geographic profitability.
5. **Business Insights** – Identified profitable segments, loss-making areas, and patterns requiring further business investigation.

## Key Findings

- Total sales: **$2.297M**
- Total profit: **$286.397K**
- Overall profit margin: **12.47%**
- Technology generated approximately **$145.455K** in profit.
- Furniture had a substantially lower profit margin than Technology and Office Supplies.
- Tables, Bookcases, and Supplies were loss-making sub-categories.
- The Central region recorded a lower profit margin than the other regions.
- Higher discount bands showed significant losses, indicating areas for further pricing and discount-policy investigation.

*Observed associations do not establish that discounts alone caused losses.*

## Power BI Dashboard

The dashboard includes:

- Executive Overview
- Discount Analysis
- Geographic Analysis

Dashboard file: `reports/Retail_Profitability_Dashboard.pbix`

## Repository Structure

```text
ecommerce-intelligence/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── exploratory_analysis.ipynb
├── src/
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── visualizations.py
│   └── analysis.py
├── sql/
│   ├── schema.sql
│   ├── analysis.sql
│   ├── business_analysis.sql
│   └── data_quality.sql
├── reports/
│   └── Retail_Profitability_Dashboard.pbix
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Harshith-pabbi/retail-profitability-analytics.git
cd retail-profitability-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the analysis notebook

```bash
jupyter notebook
```

Open `notebooks/exploratory_analysis.ipynb`.

## PostgreSQL

The project includes SQL scripts for database schema creation, analytical queries, business analysis, and data-quality validation.

To use the PostgreSQL workflow:

1. Install PostgreSQL.
2. Create a project database.
3. Execute `sql/schema.sql`.
4. Load the dataset into the corresponding table.
5. Run the analytical and data-quality SQL scripts.

Update database connection settings locally as needed. Do not commit credentials or `.env` files.

## Dataset

This project uses the Sample Superstore retail dataset.

The dataset contains sales transactions with fields including order shipping details, customer segment, geography, product category, sales, quantity, discount, and profit.

The raw dataset is intentionally excluded from version control. Obtain the dataset separately and place it in `data/raw/` before running the workflow.

## Limitations

- This is a historical retail sales analysis, not a real-time ecommerce analytics platform.
- The dataset does not provide a complete ecommerce event stream or detailed customer journey tracking.
- Discount-profit relationships are observational and should not be interpreted as causal without further analysis.
- Results depend on the source dataset and its definitions.

## Author

**Harshith Pabbi**

GitHub: [Harshith-pabbi](https://github.com/Harshith-pabbi)

Project Repository: [Retail Profitability Analytics](https://github.com/Harshith-pabbi/retail-profitability-analytics)
