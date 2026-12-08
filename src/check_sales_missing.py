import pandas as pd

sales = pd.read_csv("data/sales_daily.csv")

print("Missing values in each column:")
print(sales.isnull().sum())

print("\nData types:")
print(sales.dtypes)

print("\nSales summary:")
print(sales.describe())
