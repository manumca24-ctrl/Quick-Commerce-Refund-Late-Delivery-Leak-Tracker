import pandas as pd

# Load the dataset (adjust the path if your CSV is in a different folder)
df = pd.read_csv('../01_raw_evidence/india_quick_commerce_orders.csv')

print("=== BASIC INFO ===")
print(f"Total Rows: {len(df):,}")
print(f"Total Columns: {len(df.columns)}")
print("\n=== COLUMN NAMES ===")
print(df.columns.tolist())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())
print("\n=== DUPLICATE & REFUND AUDIT ===")
print(f"Duplicate Order IDs: {df['order_id'].duplicated().sum():,}")
print(f"Total Refund (Out of Stock): INR {df['refund_out_of_stock'].sum():,.2f}")

print("\n=== ORDER STATUS COUNTS ===")
print(df['order_status'].value_counts())

print("\n=== TOP 5 CITIES BY REFUND LOSS ===")
print(df.groupby('city')['refund_out_of_stock'].sum().sort_values(ascending=False).head(5))