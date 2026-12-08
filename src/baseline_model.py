import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

DATA_DIR = "data/processed"

test = pd.read_csv(
    f"{DATA_DIR}/test_data.csv",
    parse_dates=["Date"]
)

# Actual and predicted sales
y_true = test["Units_Sold"]
y_pred = test["sales_lag_7"]

# Evaluation metrics
mae = mean_absolute_error(y_true, y_pred)
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
wape = np.abs(y_true - y_pred).sum() / y_true.sum() * 100

print("BASELINE MODEL RESULTS")
print("----------------------")
print(f"MAE:  {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"WAPE: {wape:.2f}%")

print("\nSample predictions:")
print(pd.DataFrame({
    "Actual Sales": y_true.head(10),
    "Predicted Sales": y_pred.head(10)
}).to_string(index=False))
