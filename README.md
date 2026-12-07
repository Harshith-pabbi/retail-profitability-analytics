# Ecommerce Intelligence

A starter workspace for ecommerce data cleaning, analysis, SQL, and reporting.

## Project layout

- `data/raw/` - source data; keep original files unchanged.
- `data/processed/` - cleaned or transformed data.
- `notebooks/` - exploratory analysis notebooks.
- `src/` - reusable Python data cleaning and analysis code.
- `sql/` - database schema, data quality checks, and business queries.
- `dashboards/` - dashboard files and related assets.
- `reports/` - exported analysis and business reports.

## Setup

```bash
python -m venv .venv
```

Activate the virtual environment, then install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start Jupyter with:

```bash
jupyter notebook
```
