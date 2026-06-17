import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/data.csv", encoding="latin1")

print("Original Shape:", df.shape)

df.dropna(inplace=True)

df = df[df["Quantity"] > 0]
df = df[df["UnitPrice"] > 0]

print("Cleaned Shape:", df.shape)

print(df.head())

# Revenue Calculation
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nTotal Revenue:")
print(df["Revenue"].sum())

# -----------------------------
# Top 10 Countries by Revenue
# -----------------------------

country_sales = df.groupby("Country")["Revenue"].sum()

top_countries = country_sales.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Countries:")
print(top_countries)

plt.figure(figsize=(10,5))
top_countries.plot(kind="bar")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig("src/outputs/top_countries_revenue.png")
plt.show()

# Top 10 Products by Revenue

top_products = (
    df.groupby("Description")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\nTop 10 Products:")
print(top_products)

plt.figure(figsize=(10, 6))
top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("src/outputs/top_products_revenue.png")
plt.show()

# Monthly Revenue Trend

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.tight_layout()
plt.savefig("src/outputs/monthly_revenue_trend.png")
plt.show()