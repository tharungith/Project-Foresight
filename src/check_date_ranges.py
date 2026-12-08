import pandas as pd

sales = pd.read_csv("data/sales_daily.csv")
inventory = pd.read_csv("data/processed/inventory_matched.csv")
calendar = pd.read_csv("data/calendar.csv")

sales["Date"] = pd.to_datetime(sales["Date"])
inventory["Snapshot_Date"] = pd.to_datetime(inventory["Snapshot_Date"])
calendar["date"] = pd.to_datetime(calendar["date"])

print("SALES DATE RANGE")
print(sales["Date"].min(), "to", sales["Date"].max())

print("\nINVENTORY DATE RANGE")
print(inventory["Snapshot_Date"].min(), "to", inventory["Snapshot_Date"].max())

print("\nCALENDAR DATE RANGE")
print(calendar["date"].min(), "to", calendar["date"].max())

print("\nSALES ROWS:", len(sales))
print("INVENTORY ROWS:", len(inventory))
print("CALENDAR ROWS:", len(calendar))
