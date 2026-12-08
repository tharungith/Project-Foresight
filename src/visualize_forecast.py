
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load forecast data
forecast = pd.read_csv("reports/future_sales_forecast.csv")
forecast["Date"] = pd.to_datetime(forecast["Date"])

# Aggregate predicted sales across all SKUs
daily_forecast = (
    forecast.groupby("Date")["Predicted_Sales"]
    .sum()
    .reset_index()
)

# Create forecast chart
plt.figure(figsize=(14, 6))

plt.plot(
    daily_forecast["Date"],
    daily_forecast["Predicted_Sales"],
    marker="o",
    label="Forecasted Sales"
)

plt.title("30-Day Future Demand Forecast")
plt.xlabel("Date")
plt.ylabel("Predicted Units Sold")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save chart
Path("reports").mkdir(exist_ok=True)

plt.savefig(
    "reports/future_demand_forecast.png",
    dpi=300
)

plt.show()

print("Forecast visualization saved successfully.")
print("Total forecasted demand:",
      round(daily_forecast["Predicted_Sales"].sum(), 2))
