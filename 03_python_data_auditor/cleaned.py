from pathlib import Path
import pandas as pd

input_path = Path("../01_raw_evidence/india_quick_commerce_orders.csv")
output_path = input_path.parent / "india_quick_commerce_orders_cleaned.csv"

df = pd.read_csv(input_path)

print("=== BEFORE CLEANING ===")
print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
print(f"Duplicate Order IDs: {df['order_id'].duplicated().sum():,}")
print(f"Total Refund (Out of Stock): INR {df['refund_out_of_stock'].sum():,.2f}")

# 1. Clean column names and whitespace in text columns
df_clean = df.copy()
df_clean.columns = [c.strip() for c in df_clean.columns]

obj_cols = df_clean.select_dtypes(include="object").columns
for col in obj_cols:
    df_clean[col] = df_clean[col].astype(str).str.strip()
    df_clean.loc[df_clean[col].isin(["", "nan", "NaN", "None", "NULL", "null"]), col] = pd.NA

# 2. Normalize key fields (safe guards for optional columns)
df_clean["order_id"] = df_clean["order_id"].astype(str).str.strip()
df_clean = df_clean.dropna(subset=["order_id"])
df_clean = df_clean.drop_duplicates(subset=["order_id"], keep="first")

if "city" in df_clean.columns:
    df_clean["city"] = df_clean["city"].str.title()

if "order_status" in df_clean.columns:
    df_clean["order_status"] = df_clean["order_status"].str.lower()

if "order_date" in df_clean.columns:
    df_clean["order_date"] = pd.to_datetime(df_clean["order_date"], errors="coerce")

df_clean["refund_out_of_stock"] = (
    pd.to_numeric(df_clean["refund_out_of_stock"], errors="coerce").fillna(0)
)

print("\n=== AFTER CLEANING ===")
print(f"Rows: {len(df_clean):,} | Columns: {len(df_clean.columns)}")
print(f"Missing Values:\n{df_clean.isnull().sum()}")
print(f"Duplicate Order IDs: {df_clean['order_id'].duplicated().sum():,}")
print(f"Total Refund (Out of Stock): INR {df_clean['refund_out_of_stock'].sum():,.2f}")

if "order_status" in df_clean.columns:
    print("\n=== ORDER STATUS COUNTS ===")
    print(df_clean["order_status"].value_counts(dropna=False))

if "city" in df_clean.columns:
    print("\n=== TOP 5 CITIES BY REFUND LOSS ===")
    print(
        df_clean.groupby("city")["refund_out_of_stock"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

# 3. Save cleaned CSV into the same folder as the source file
df_clean.to_csv(output_path, index=False, encoding="utf-8-sig")
print(f"\nSaved cleaned CSV to: {output_path.resolve()}")