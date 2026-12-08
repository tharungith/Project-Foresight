import pandas as pd
import numpy as np
import joblib

from pathlib import Path
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

DATA_DIR = Path("data/processed")
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

train = pd.read_csv(DATA_DIR / "train_data.csv")
test = pd.read_csv(DATA_DIR / "test_data.csv")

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

X_train = train[features]
y_train = train["Units_Sold"]

X_test = test[features]
y_test = test["Units_Sold"]

model = XGBRegressor(
    n_estimators=500,
    max_depth=6,
    learning_rate=0.05,
    objective="reg:squarederror",
    random_state=42,
    n_jobs=-1
)

print("Training XGBoost model...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)
predictions = np.maximum(predictions, 0)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
wape = np.abs(y_test - predictions).sum() / y_test.sum() * 100

print("\nXGBOOST MODEL RESULTS")
print("---------------------")
print(f"MAE:  {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"WAPE: {wape:.2f}%")

joblib.dump(model, MODEL_DIR / "xgboost_model.pkl")

print("\nModel saved to models/xgboost_model.pkl")
