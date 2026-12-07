from pathlib import Path
import pandas as pd

df = pd.read_csv("data/processed/superstore_cleaned.csv")

print("\n========== OVERALL BUSINESS KPIs ==========")

sales = df["Sales"].sum()
profit = df["Profit"].sum()
quantity = df["Quantity"].sum()
margin = profit / sales * 100

print(f"Total Sales: ${sales:,.2f}")
print(f"Total Profit: ${profit:,.2f}")
print(f"Total Quantity Sold: {quantity:,}")
print(f"Overall Profit Margin: {margin:.2f}%")

print("\n========== CATEGORY PERFORMANCE ==========")

category = df.groupby("Category").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum")
)

category["Profit Margin %"] = category["Profit"] / category["Revenue"] * 100
print(category.sort_values("Revenue", ascending=False).round(2))

print("\n========== SUBCATEGORY PERFORMANCE ==========")

subcategory = df.groupby("Sub-Category").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)

subcategory["Profit Margin %"] = subcategory["Profit"] / subcategory["Revenue"] * 100

print("\nTop 5 profitable subcategories:")
print(subcategory.sort_values("Profit", ascending=False).head(5).round(2))

print("\nBottom 5 subcategories by profit:")
print(subcategory.sort_values("Profit").head(5).round(2))

print("\n========== REGIONAL PERFORMANCE ==========")

region = df.groupby("Region").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)

region["Profit Margin %"] = region["Profit"] / region["Revenue"] * 100
print(region.sort_values("Profit", ascending=False).round(2))

print("\n========== STATE PERFORMANCE ==========")

state = df.groupby("State").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
)

print("\n10 most profitable states:")
print(state.sort_values("Profit", ascending=False).head(10).round(2))

print("\n10 states with lowest profit:")
print(state.sort_values("Profit").head(10).round(2))

print("\n========== DISCOUNT ANALYSIS ==========")

discount = df.groupby("Discount").agg(
    Records=("Sales", "count"),
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Average_Profit=("Profit", "mean")
)

discount["Profit Margin %"] = discount["Profit"] / discount["Revenue"] * 100
print(discount.round(2))

print("\nEDA analysis completed.")
