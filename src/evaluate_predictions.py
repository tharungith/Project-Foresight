import matplotlib.dates as mdates
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from pathlib import Path


test = pd.read_csv("data/processed/test_data.csv")

features = [
    "sales_lag_1", "sales_lag_7", "sales_lag_14",
    "sales_rolling_mean_7", "sales_rolling_mean_30",
    "day", "day_of_week", "month", "is_weekend",
    "Promotion", "is_holiday", "Current_Stock",
    "On_Order", "Lead_Time_Days", "Safety_Stock",
    "stock_coverage_ratio", "stock_below_safety"
]

model = joblib.load("models/xgboost_model.pkl")

test["Predicted_Sales"] = np.maximum(
    model.predict(test[features]), 0
)

# Aggregate sales across all 50 SKUs per day
daily = test.groupby("Date").agg(
    Actual_Sales=("Units_Sold", "sum"),
    Predicted_Sales=("Predicted_Sales", "sum")
).reset_index()

plt.figure(figsize=(14, 6))
plt.plot(daily["Date"], daily["Actual_Sales"], label="Actual Sales")
plt.plot(daily["Date"], daily["Predicted_Sales"], label="Predicted Sales")

plt.title("Actual vs Predicted Daily Sales - XGBoost")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.legend()
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))

plt.xticks(rotation=0)
plt.tight_layout()

Path("reports").mkdir(exist_ok=True)
plt.savefig("reports/actual_vs_predicted.png", dpi=300)
plt.show()

print("Chart saved to reports/actual_vs_predicted.png")
print("\nDaily evaluation period:", daily["Date"].min(), "to", daily["Date"].max())

import matplotlib.dates as mdates

