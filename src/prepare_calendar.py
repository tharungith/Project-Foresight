import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

calendar = pd.read_csv(
    DATA_DIR / "processed" / "calendar_cleaned.csv"
)

# Replace missing event names with explicit labels
calendar["holiday"] = calendar["holiday"].fillna("No Holiday")

calendar["promotion_event"] = (
    calendar["promotion_event"].fillna("No Promotion Event")
)

# Save prepared calendar
output_path = DATA_DIR / "processed" / "calendar_prepared.csv"
calendar.to_csv(output_path, index=False)

print("Total rows:", len(calendar))
print("\nHoliday categories:")
print(calendar["holiday"].value_counts())

print("\nPromotion categories:")
print(calendar["promotion_event"].value_counts())

print("\nRemaining missing values:", calendar.isnull().sum().sum())
print("\nSaved to:", output_path)
