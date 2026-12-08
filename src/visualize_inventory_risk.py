
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load inventory risk report
risk = pd.read_csv("reports/inventory_risk_analysis.csv")

# Sort products by days of stock
risk = risk.sort_values("Days_of_Stock")

# Create chart
plt.figure(figsize=(15, 8))

colors = risk["Inventory_Risk"].map({
    "High Risk": "red",
    "Medium Risk": "orange",
    "Low Risk": "green"
})

plt.bar(
    risk["SKU"],
    risk["Days_of_Stock"],
    color=colors
)

plt.axhline(
    risk["Lead_Time_Days"].mean(),
    linestyle="--",
    color="black",
    label="Average Supplier Lead Time"
)

plt.title("Inventory Risk Analysis by SKU")
plt.xlabel("SKU")
plt.ylabel("Estimated Days of Stock")
plt.xticks(rotation=90)
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# Save chart
Path("reports").mkdir(exist_ok=True)

plt.savefig(
    "reports/inventory_risk_chart.png",
    dpi=300
)

plt.show()

print("Inventory risk chart saved successfully.")
