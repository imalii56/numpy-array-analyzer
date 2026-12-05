
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of records
n = int(input())

# Read sales data
labels = []
sales = []

for i in range(n):
    label, sale = input().split()
    labels.append(label)
    sales.append(float(sale))

# Create DataFrame
df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Create line chart using Matplotlib
plt.figure(figsize=(8, 5))
plt.plot(labels, sales, marker='o')

plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Create bar chart using Seaborn
plt.figure(figsize=(8, 5))

sns.barplot(x=range(n), y=sales)

plt.xticks(range(n), labels)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Calculate total sales
total = df["Sales"].sum()

# Find highest sales (first record in case of a tie)
max_index = df["Sales"].idxmax()
highest_label = df.loc[max_index, "Label"]
highest_sales = df.loc[max_index, "Sales"]

# Display results
print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")
