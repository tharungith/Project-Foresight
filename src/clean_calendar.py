import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

calendar = pd.read_csv(DATA_DIR / "calendar.csv")

# Convert date column
calendar["date"] = pd.to_datetime(calendar["date"])

# Sort by date
calendar = calendar.sort_values("date").reset_index(drop=True)

# Inspect missing values
print("Missing values before cleaning:")
print(calendar.isnull().sum())

# Save without changing missing values
output_path = DATA_DIR / "processed" / "calendar_cleaned.csv"
calendar.to_csv(output_path, index=False)

print("\nTotal calendar rows:", len(calendar))
print("Unique dates:", calendar["date"].nunique())
print("Date data type:", calendar["date"].dtype)
print("\nSaved to:", output_path)
