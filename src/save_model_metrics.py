import pandas as pd
from pathlib import Path

metrics = {
    "Model": ["Baseline", "XGBoost"],
    "MAE": [3.81, 2.73],
    "RMSE": [4.99, 3.54],
    "WAPE (%)": [31.83, 22.80]
}

df = pd.DataFrame(metrics)

Path("reports").mkdir(exist_ok=True)

df.to_csv("reports/model_metrics.csv", index=False)

print("MODEL PERFORMANCE COMPARISON")
print(df.to_string(index=False))
print("\nSaved to reports/model_metrics.csv")