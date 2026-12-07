from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/superstore_cleaned.csv")

OUTPUT = Path("reports/figures")
OUTPUT.mkdir(parents=True, exist_ok=True)

EXPORT = Path("data/processed")
EXPORT.mkdir(parents=True, exist_ok=True)

# Category analysis
category = df.groupby("Category", as_index=False).agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum")
)
category["Profit Margin"] = category["Profit"] / category["Revenue"]
category.to_csv(EXPORT / "category_summary.csv", index=False)

# Subcategory analysis
subcategory = df.groupby("Sub-Category", as_index=False).agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)
subcategory["Profit Margin"] = subcategory["Profit"] / subcategory["Revenue"]
subcategory.to_csv(EXPORT / "subcategory_summary.csv", index=False)

# Regional analysis
region = df.groupby("Region", as_index=False).agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)
region["Profit Margin"] = region["Profit"] / region["Revenue"]
region.to_csv(EXPORT / "region_summary.csv", index=False)

# State analysis
state = df.groupby("State", as_index=False).agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)
state["Profit Margin"] = state["Profit"] / state["Revenue"]
state.to_csv(EXPORT / "state_summary.csv", index=False)

# Discount analysis
discount = df.groupby("Discount", as_index=False).agg(
    Records=("Sales", "count"),
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)
discount["Profit Margin"] = discount["Profit"] / discount["Revenue"]
discount.to_csv(EXPORT / "discount_summary.csv", index=False)

# Chart 1: Category revenue
plt.figure(figsize=(9, 5))
plt.bar(category["Category"], category["Revenue"])
plt.title("Revenue by Category")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig(OUTPUT / "revenue_by_category.png", dpi=160)
plt.close()

# Chart 2: Profit by subcategory
sub_sorted = subcategory.sort_values("Profit")
plt.figure(figsize=(12, 7))
plt.barh(sub_sorted["Sub-Category"], sub_sorted["Profit"])
plt.axvline(0, linewidth=1)
plt.title("Profit by Subcategory")
plt.xlabel("Profit ($)")
plt.tight_layout()
plt.savefig(OUTPUT / "profit_by_subcategory.png", dpi=160)
plt.close()

# Chart 3: Regional profit
region_sorted = region.sort_values("Profit", ascending=False)
plt.figure(figsize=(8, 5))
plt.bar(region_sorted["Region"], region_sorted["Profit"])
plt.title("Profit by Region")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig(OUTPUT / "profit_by_region.png", dpi=160)
plt.close()

# Chart 4: Discount vs profit
plt.figure(figsize=(9, 5))
plt.bar(discount["Discount"].astype(str), discount["Profit"])
plt.axhline(0, linewidth=1)
plt.title("Profit by Discount Level")
plt.xlabel("Discount")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig(OUTPUT / "profit_by_discount.png", dpi=160)
plt.close()

print("Summary CSV files exported:")
for file in EXPORT.glob("*_summary.csv"):
    print(file)

print("\nCharts created:")
for file in OUTPUT.glob("*.png"):
    print(file)

print("\nVisualization and export pipeline completed.")
