
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# Load historical data and trained model
data = pd.read_csv("data/processed/sales_features.csv")
data["Date"] = pd.to_datetime(data["Date"])

model = joblib.load("models/xgboost_model.pkl")

# Features used by the trained XGBoost model
features = [
    "sales_lag_1", "sales_lag_7", "sales_lag_14",
    "sales_rolling_mean_7", "sales_rolling_mean_30",
    "day", "day_of_week", "month", "is_weekend",
    "Promotion", "is_holiday", "Current_Stock",
    "On_Order", "Lead_Time_Days", "Safety_Stock",
    "stock_coverage_ratio", "stock_below_safety"
]

forecast_days = 30
forecast_results = []

# Forecast separately for each SKU
for sku in sorted(data["SKU"].unique()):

    sku_data = data[data["SKU"] == sku].sort_values("Date")

    history = sku_data["Units_Sold"].astype(float).tolist()

    last_date = sku_data["Date"].max()
    inventory = sku_data.iloc[-1]

    # Generate one-day-ahead predictions recursively
    for day_number in range(1, forecast_days + 1):

        forecast_date = last_date + pd.Timedelta(days=day_number)

        rolling_7 = np.mean(history[-7:])
        rolling_30 = np.mean(history[-30:])

        row = {
            "sales_lag_1": history[-1],
            "sales_lag_7": history[-7],
            "sales_lag_14": history[-14],
            "sales_rolling_mean_7": rolling_7,
            "sales_rolling_mean_30": rolling_30,
            "day": forecast_date.day,
            "day_of_week": forecast_date.dayofweek,
            "month": forecast_date.month,
            "is_weekend": int(forecast_date.dayofweek >= 5),

            # Assumptions when future calendar data is unavailable
            "Promotion": 0,
            "is_holiday": 0,

            # Hold the latest available inventory snapshot constant
            "Current_Stock": inventory["Current_Stock"],
            "On_Order": inventory["On_Order"],
            "Lead_Time_Days": inventory["Lead_Time_Days"],
            "Safety_Stock": inventory["Safety_Stock"],

            "stock_coverage_ratio": (
                inventory["Current_Stock"] / (rolling_30 + 1)
            ),
            "stock_below_safety": int(
                inventory["Current_Stock"] < inventory["Safety_Stock"]
            )
        }

        prediction = max(
            0,
            float(model.predict(pd.DataFrame([row])[features])[0])
        )

        forecast_results.append({
            "Date": forecast_date,
            "SKU": sku,
            "Predicted_Sales": round(prediction, 2)
        })

        # Use the prediction as history for the next forecast day
        history.append(prediction)

# Save forecast results
forecast = pd.DataFrame(forecast_results)

Path("reports").mkdir(exist_ok=True)

forecast.to_csv(
    "reports/future_sales_forecast.csv",
    index=False
)

print("FUTURE SALES FORECAST")
print("---------------------")
print("Forecast rows:", len(forecast))
print("Number of SKUs:", forecast["SKU"].nunique())
print("Forecast period:", forecast["Date"].min(), "to", forecast["Date"].max())
print("\nSample predictions:")
print(forecast.head(10).to_string(index=False))

print("\nTotal predicted sales by SKU:")
print(
    forecast.groupby("SKU")["Predicted_Sales"]
    .sum()
    .head(10)
    .to_string()
)

print("\nSaved to reports/future_sales_forecast.csv")
