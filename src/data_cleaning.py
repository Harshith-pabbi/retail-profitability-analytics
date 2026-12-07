from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/ecommerce.csv")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH)

# Preserve baseline metrics
original_rows = len(df)
original_sales = df["Sales"].sum()
original_profit = df["Profit"].sum()

# Normalize whitespace in text columns
text_columns = df.select_dtypes(include=["object", "str"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# Postal codes are identifiers, not numeric measurements.
# Convert to 5-character strings to preserve leading zeros.
df["Postal Code"] = (
    df["Postal Code"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.zfill(5)
)

# Validate essential business measures
if (df["Sales"] < 0).any():
    raise ValueError("Unexpected negative sales detected.")

if (df["Quantity"] <= 0).any():
    raise ValueError("Unexpected non-positive quantity detected.")

if not df["Discount"].between(0, 1).all():
    raise ValueError("Discount values outside expected 0-1 range.")

# Preserve negative profits: they represent real losses.
df["Profit Margin"] = df["Profit"] / df["Sales"]

# Save cleaned dataset retaining every record
cleaned_path = OUTPUT_DIR / "superstore_cleaned.csv"
df.to_csv(cleaned_path, index=False)

# Produce a deduplication candidate for comparison
deduplicated = df.drop_duplicates().copy()

candidate_path = OUTPUT_DIR / "superstore_deduplicated_candidate.csv"
deduplicated.to_csv(candidate_path, index=False)

print("\n===== CLEANING SUMMARY =====")
print("Original rows:", original_rows)
print("Rows retained in cleaned dataset:", len(df))
print("Exact duplicate rows removed in candidate:", original_rows - len(deduplicated))
print("Candidate rows:", len(deduplicated))

print("\n===== FINANCIAL COMPARISON =====")
print(f"Original sales: ${original_sales:,.2f}")
print(f"Deduplicated sales: ${deduplicated['Sales'].sum():,.2f}")
print(f"Sales difference: ${original_sales - deduplicated['Sales'].sum():,.2f}")

print(f"\nOriginal profit: ${original_profit:,.2f}")
print(f"Deduplicated profit: ${deduplicated['Profit'].sum():,.2f}")
print(f"Profit difference: ${original_profit - deduplicated['Profit'].sum():,.2f}")

print("\nCleaned file:", cleaned_path)
print("Deduplicated candidate:", candidate_path)
print("\nCleaning completed successfully.")
