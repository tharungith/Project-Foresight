import pandas as pd

calendar = pd.read_csv(
    "data/processed/calendar_cleaned.csv"
)

print("Holiday values:")
print(calendar["holiday"].value_counts(dropna=False))

print("\nPromotion event values:")
print(calendar["promotion_event"].value_counts(dropna=False))

print("\nIs holiday values:")
print(calendar["is_holiday"].value_counts(dropna=False))

print("\nSample rows with missing holiday:")
print(
    calendar[calendar["holiday"].isnull()]
    [["date", "holiday", "is_holiday"]]
    .head(10)
)

print("\nSample rows with missing promotion event:")
print(
    calendar[calendar["promotion_event"].isnull()]
    [["date", "promotion_event"]]
    .head(10)
)
