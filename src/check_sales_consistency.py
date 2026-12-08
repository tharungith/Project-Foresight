import pandas as pd

sales = pd.read_csv("data/sales_daily.csv")

sales["Expected_Revenue"] = (
    sales["Units_Sold"] * sales["Price"]
)

sales["Revenue_Difference"] = (
    sales["Revenue"] - sales["Expected_Revenue"]
).abs()

print("Revenue mismatches:",
      (sales["Revenue_Difference"] > 0.01).sum())

print("\nPromotion values:")
print(sales["Promotion"].value_counts())

print("\nUnits sold distribution:")
print(sales["Units_Sold"].describe())

print("\nNegative values:")
print((sales[["Units_Sold", "Revenue", "Price"]] < 0).sum())
