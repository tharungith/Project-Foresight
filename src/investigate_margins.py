import pandas as pd

sku = pd.read_csv(
    "data/processed/sku_master_cleaned.csv"
)

negative = sku[sku["Gross_Margin_Per_Unit"] < 0]

print("Products with negative gross margins:")
print(
    negative[
        [
            "SKU",
            "Product_Name",
            "Cost_Price",
            "Selling_Price",
            "Gross_Margin_Per_Unit"
        ]
    ].to_string(index=False)
)

print("\nTotal negative-margin products:", len(negative))
