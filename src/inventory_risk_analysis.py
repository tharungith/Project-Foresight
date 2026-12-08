
import pandas as pd
from pathlib import Path

# Load inventory and future forecast data
inventory = pd.read_csv(
    "data/processed/inventory_matched.csv"
)

forecast = pd.read_csv(
    "reports/future_sales_forecast.csv"
)

inventory["Snapshot_Date"] = pd.to_datetime(
    inventory["Snapshot_Date"]
)

forecast["Date"] = pd.to_datetime(forecast["Date"])

# Get the latest available inventory snapshot
latest_date = inventory["Snapshot_Date"].max()

latest_inventory = inventory[
    inventory["Snapshot_Date"] == latest_date
].copy()

# Calculate average daily forecast demand per SKU
forecast_demand = (
    forecast.groupby("SKU")["Predicted_Sales"]
    .mean()
    .reset_index(name="Average_Daily_Demand")
)

# Merge inventory with forecast demand
risk = latest_inventory.merge(
    forecast_demand,
    on="SKU",
    how="left",
    validate="one_to_one"
)

# Estimate days of stock coverage
risk["Days_of_Stock"] = (
    risk["Current_Stock"] /
    risk["Average_Daily_Demand"].replace(0, float("nan"))
)

# Calculate estimated lead-time demand
risk["Lead_Time_Demand"] = (
    risk["Average_Daily_Demand"] *
    risk["Lead_Time_Days"]
)

# Assign inventory risk
def classify_risk(row):
    if row["Days_of_Stock"] < row["Lead_Time_Days"]:
        return "High Risk"
    elif row["Current_Stock"] < row["Safety_Stock"]:
        return "Medium Risk"
    else:
        return "Low Risk"

risk["Inventory_Risk"] = risk.apply(
    classify_risk,
    axis=1
)

# Sort highest-risk products first
risk = risk.sort_values(
    "Days_of_Stock",
    ascending=True
)

# Save results
Path("reports").mkdir(exist_ok=True)

risk.to_csv(
    "reports/inventory_risk_analysis.csv",
    index=False
)

print("INVENTORY RISK ANALYSIS")
print("-----------------------")

print(
    risk[
        [
            "SKU",
            "Current_Stock",
            "Average_Daily_Demand",
            "Lead_Time_Days",
            "Days_of_Stock",
            "Inventory_Risk"
        ]
    ].head(15).to_string(index=False)
)

print("\nRisk category summary:")
print(risk["Inventory_Risk"].value_counts())

print("\nSaved to reports/inventory_risk_analysis.csv")