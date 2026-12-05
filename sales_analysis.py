
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read number of records
n = int(input())

# Read sales records
records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "product": product,
        "category": category,
        "quantity": int(quantity),
        "unit_price": float(price)
    })

# Create Pandas DataFrame
df = pd.DataFrame(records)

# Calculate revenue for each record
df["revenue"] = df["quantity"] * df["unit_price"]

# Display individual revenues
print("Record-wise Revenue:")
for row in df.itertuples():
    print(f"{row.product}: {row.revenue:.2f}")

# Calculate total revenue
total_revenue = df["revenue"].sum()

print(f"\nTotal Revenue: {total_revenue:.2f}")

# Group records by product
product_summary = df.groupby(
    "product"
)["revenue"].sum().reset_index()

# Sort by revenue descending and product alphabetically
product_summary = product_summary.sort_values(
    by=["revenue", "product"],
    ascending=[False, True]
)

# Identify product with highest revenue
highest_product = product_summary.iloc[0]

print(
    f"Highest Revenue Product: "
    f"{highest_product['product']} "
    f"({highest_product['revenue']:.2f})"
)

# Calculate category-wise revenue
category_summary = df.groupby(
    "category"
)["revenue"].sum().reset_index()

# Sort categories alphabetically
category_summary = category_summary.sort_values(
    by="category"
)

print("\nCategory-wise Revenue:")

for row in category_summary.itertuples():
    print(f"{row.category}: {row.revenue:.2f}")

# Save category report as CSV
category_summary.to_csv(
    "category_report.csv",
    index=False,
    float_format="%.2f"
)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    data=category_summary,
    x="category",
    y="revenue"
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()

# Save chart
plt.savefig("category_sales.png")

plt.show()
