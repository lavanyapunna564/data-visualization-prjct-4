import pandas as pd

df = pd.read_csv("Sold_Fleet_Equipment.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())
df["SALE_DATE"] = pd.to_datetime(df["SALE_DATE"])
df["Sale_Year"] = df["SALE_DATE"].dt.year
df["Sale_Month"] = df["SALE_DATE"].dt.month
import matplotlib.pyplot as plt

brand_revenue = (
    df.groupby("MAKE")["SALE_PRICE"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,5))
brand_revenue.plot(kind="bar")

plt.title("Top 10 Brands by Revenue")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig("charts top_brands_revenue.png")
plt.show()
equipment_count = df["Equipment Type"].value_counts().head(10)

plt.figure(figsize=(10,5))
equipment_count.plot(kind="bar")

plt.title("Most Sold Equipment Types")
plt.tight_layout()

plt.savefig("charts equipment_type.png")
plt.show()
plt.figure(figsize=(10,5))

df["SALE_PRICE"].hist(bins=20)

plt.title("Sale Price Distribution")
plt.xlabel("Sale Price")

plt.tight_layout()

plt.savefig("charts sale_price_distribution.png")
plt.show()
auction_revenue = (
    df.groupby("SOLD_BY")["SALE_PRICE"]
      .sum()
      .sort_values(ascending=False)
)

plt.figure(figsize=(10,5))

auction_revenue.plot(kind="bar")

plt.title("Revenue by Auction Platform")

plt.tight_layout()

plt.savefig("charts auction_revenue.png")
plt.show()
df["Age"] = 2025 - df["YEAR"]

plt.figure(figsize=(10,5))

plt.scatter(
    df["Age"],
    df["SALE_PRICE"]
)

plt.title("Vehicle Age vs Sale Price")
plt.xlabel("Age")
plt.ylabel("Sale Price")

plt.tight_layout()

plt.savefig("charts age_vs_price.png")
plt.show()