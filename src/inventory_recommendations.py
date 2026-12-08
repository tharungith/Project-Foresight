import pandas as pd
import numpy as np
from pathlib import Path

# Load inventory risk analysis
df = pd.read_csv("reports/inventory_risk_analysis.csv")

# Convert numeric fields safely
numeric_cols = [
    "Current_Stock",
    "On_Order",
    "Lead_Time_Days",
    "Safety_Stock",
    "Reorder_Point",
    "Average_Daily_Demand",
    "Days_of_Stock",
    "Lead_Time_Demand"
]

for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# Calculate available stock including pending orders
df["Available_Stock"] = df["Current_Stock"] + df["On_Order"]

# Calculate target inventory
df["Target_Stock"] = (
    df["Lead_Time_Demand"] + df["Safety_Stock"]
).clip(lower=df["Reorder_Point"])

# Calculate recommended order quantity
df["Recommended_Order_Qty"] = np.ceil(
    (df["Target_Stock"] - df["Available_Stock"]).clip(lower=0)
).astype(int)

# Assign urgency
def get_urgency(row):
    if row["Inventory_Risk"] == "High Risk":
        return "Critical"
    elif row["Inventory_Risk"] == "Medium Risk":
        return "High"
    elif row["Recommended_Order_Qty"] > 0:
        return "Medium"
    return "Low"

df["Urgency"] = df.apply(get_urgency, axis=1)

# Generate recommended actions
def get_action(row):
    if row["Recommended_Order_Qty"] > 0:
        return (
            f"Place order for {row['Recommended_Order_Qty']} units"
        )
    elif row["Inventory_Risk"] == "High Risk" and row["On_Order"] > 0:
        return "Expedite and track incoming purchase order"
    elif row["Inventory_Risk"] == "High Risk":
        return "Urgent replenishment review required"
    elif row["Recommended_Order_Qty"] == 0:
        return "Continue monitoring inventory"
    return "Review inventory levels"

df["Recommended_Action"] = df.apply(get_action, axis=1)

# Sort by urgency
priority = {
    "Critical": 1,
    "High": 2,
    "Medium": 3,
    "Low": 4
}

df["_Priority"] = df["Urgency"].map(priority)
df = df.sort_values(
    ["_Priority", "Days_of_Stock"],
    ascending=[True, True]
).drop(columns="_Priority")

# Save recommendation report
Path("reports").mkdir(exist_ok=True)

output = "reports/inventory_recommendations.csv"
df.to_csv(output, index=False)

print("\nPROJECT FORESIGHT - INVENTORY RECOMMENDATIONS")
print("=" * 50)

print(
    df[
        [
            "SKU",
            "Inventory_Risk",
            "Urgency",
            "Current_Stock",
            "On_Order",
            "Recommended_Order_Qty",
            "Recommended_Action"
        ]
    ].to_string(index=False)
)

print("\nUrgency Summary:")
print(df["Urgency"].value_counts())

print(f"\nReport saved to: {output}")
