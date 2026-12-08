import pandas as pd

sales = pd.read_csv("data/sales_daily.csv")

sales["Date"] = pd.to_datetime(sales["Date"])

print("Total sales rows:", len(sales))

duplicates = sales.duplicated(
    subset=["Date", "SKU"]
)

print("Duplicate SKU-Date records:", duplicates.sum())

print("\nRecords per SKU:")
print(sales.groupby("SKU").size().value_counts())

print("\nSales rows per date:")
print(sales.groupby("Date").size().value_counts())
