import pandas as pd
import joblib
from pathlib import Path

model = joblib.load("models/xgboost_model.pkl")

features = [
    "sales_lag_1",
    "sales_lag_7",
    "sales_lag_14",
    "sales_rolling_mean_7",
    "sales_rolling_mean_30",
    "day",
    "day_of_week",
    "month",
    "is_weekend",
    "Promotion",
    "is_holiday",
    "Current_Stock",
    "On_Order",
    "Lead_Time_Days",
    "Safety_Stock",
    "stock_coverage_ratio",
    "stock_below_safety"
]

importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    "Importance", ascending=False
)

print("XGBOOST FEATURE IMPORTANCE")
print("--------------------------")
print(importance.to_string(index=False))

print("\nTop 5 most important features:")
print(importance.head(5).to_string(index=False))
