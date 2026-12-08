import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

df = pd.read_csv(
    DATA_DIR / "processed" / "sales_features.csv",
    parse_dates=["Date"]
)

# Remove rows without sufficient historical sales
required_features = [
    "sales_lag_1",
    "sales_lag_7",
    "sales_lag_14",
    "sales_rolling_mean_7",
    "sales_rolling_mean_30"
]

model_df = df.dropna(subset=required_features).copy()

# Chronological train-test split
train = model_df[model_df["Date"] < "2025-10-01"].copy()
test = model_df[model_df["Date"] >= "2025-10-01"].copy()

# Save datasets
train.to_csv(DATA_DIR / "processed" / "train_data.csv", index=False)
test.to_csv(DATA_DIR / "processed" / "test_data.csv", index=False)

print("Training rows:", len(train))
print("Testing rows:", len(test))

print("\nTraining date range:")
print(train["Date"].min(), "to", train["Date"].max())

print("\nTesting date range:")
print(test["Date"].min(), "to", test["Date"].max())

print("\nMissing values in training data:", train.isnull().sum().sum())
print("Missing values in testing data:", test.isnull().sum().sum())

print("\nSaved train_data.csv and test_data.csv")
