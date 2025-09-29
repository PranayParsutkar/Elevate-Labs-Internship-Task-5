import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
print("First 5 rows:")
print(df.head())
print("\nShape of dataset:", df.shape)

print("\nDataset Info:")
print(df.info())
print("\nSummary Stats:")
print(df.describe())

product_sales = df.groupby("Product")["Sales"].sum()
print("\nTotal Sales by Product:")
print(product_sales)

monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nTotal Sales by Month:")
print(monthly_sales)

product_sales.plot(kind="bar", title="Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.show()

monthly_sales.plot(kind="line", marker="o", title="Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()
