import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load master dataset
df = pd.read_csv(
    DATA_DIR / "processed" / "master_dataset.csv",
    parse_dates=["Date", "Launch_Date"]
)

# Sort chronologically for each SKU
df = df.sort_values(["SKU", "Date"]).copy()

# Date-based features
df["day"] = df["Date"].dt.day
df["day_of_week"] = df["Date"].dt.dayofweek
df["month"] = df["Date"].dt.month
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

# Previous sales features
grouped_sales = df.groupby("SKU")["Units_Sold"]

df["sales_lag_1"] = grouped_sales.shift(1)
df["sales_lag_7"] = grouped_sales.shift(7)
df["sales_lag_14"] = grouped_sales.shift(14)

# Rolling averages using past sales only
df["sales_rolling_mean_7"] = (
    df.groupby("SKU")["Units_Sold"]
    .transform(lambda x: x.shift(1).rolling(7).mean())
)

df["sales_rolling_mean_30"] = (
    df.groupby("SKU")["Units_Sold"]
    .transform(lambda x: x.shift(1).rolling(30).mean())
)

# Inventory indicators
df["stock_coverage_ratio"] = (
    df["Current_Stock"] /
    (df["sales_rolling_mean_30"] + 1)
)

df["stock_below_safety"] = (
    df["Current_Stock"] < df["Safety_Stock"]
).astype(int)

# Save feature-engineered dataset
output_path = DATA_DIR / "processed" / "sales_features.csv"
df.to_csv(output_path, index=False)

print("Feature dataset shape:", df.shape)
print("\nNew features:")
print([
    "sales_lag_1",
    "sales_lag_7",
    "sales_lag_14",
    "sales_rolling_mean_7",
    "sales_rolling_mean_30",
    "stock_coverage_ratio",
    "stock_below_safety"
])

print("\nMissing values in new features:")
print(df[[
    "sales_lag_1",
    "sales_lag_7",
    "sales_lag_14",
    "sales_rolling_mean_7",
    "sales_rolling_mean_30"
]].isnull().sum())

print("\nSaved to:", output_path)
