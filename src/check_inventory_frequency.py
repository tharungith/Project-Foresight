import pandas as pd

inventory = pd.read_csv("data/processed/inventory_matched.csv")

inventory["Snapshot_Date"] = pd.to_datetime(
    inventory["Snapshot_Date"]
)

print("Unique snapshot dates:")
print(inventory["Snapshot_Date"].drop_duplicates().sort_values().to_list())

print("\nRecords per SKU:")
print(inventory.groupby("SKU").size().value_counts())

print("\nSnapshots per month:")
print(inventory.groupby(
    inventory["Snapshot_Date"].dt.to_period("M")
).size())
