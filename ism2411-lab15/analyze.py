# ISM2411 Lab 15 — Group, Aggregate, Visualize
# Starts from Lab 14's cleaned data (data/clean_sales.csv).
# NOTE: interpretation sentences below each chart use the actual
# totals this script prints when run on that file.

import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

os.makedirs("charts", exist_ok=True)

# Load the clean sales data, parsing dates on load (the Lab 14 way).
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.shape)
print(df.dtypes)

# --- Aggregation: revenue and order count by region (.agg) ---
region_summary = df.groupby("region").agg(
    {"revenue": "sum", "order_id": "count", "quantity_sold": "sum"}
).reset_index()
print(region_summary)

# --- Chart 1: Revenue by product category (bar) ---
# Chart choice: a bar chart, because product categories are discrete
# groups and the business question is a comparison - which category
# drove the most revenue. Bars make the ranking readable at a glance.
cat_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
print(cat_revenue)

plt.figure(figsize=(10, 5))
plt.bar(cat_revenue["product_category"], cat_revenue["revenue"], color="#fbbf24")
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/revenue_by_category.png", dpi=150)
plt.show()
# Interpretation: Electronics is the clear revenue leader at about
# $3.51M - roughly 2.9x the next category (Sports, about $1.23M) and
# about 56% of the $6.23M total - because it carries the highest unit
# prices in the catalog. Toys and Clothing sit at the bottom, so an
# executive deciding where to focus promotions should start with
# Electronics.

# --- Chart 2: Monthly revenue trend (line) ---
# Chart choice: a line chart, because the question is change over
# time; a line shows the direction and any seasonal pattern in a way
# a table of 12 monthly totals cannot.
monthly = df.groupby("month")["revenue"].sum().reset_index()
print(monthly)

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#60a5fa", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/monthly_trend.png", dpi=150)
plt.show()
# Interpretation: Monthly revenue is fairly steady from January to
# November, mostly between about $460K and $600K, peaking in June
# (about $603K) with a softer May (about $371K). December shows only
# about $9.5K, but that is a data artifact, not a collapse: the
# cleaned file's dates effectively end on December 1, so December is
# a one-day stub month. Read January-November as the real trend:
# stable, with a mild mid-year lift.

# --- Chart 3: Order size distribution (histogram) ---
# Chart choice: a histogram, because revenue per order is one
# continuous variable and the question is about its shape - how many
# small orders vs. large ones - which only a distribution shows.
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=30, color="#34d399", edgecolor="black", alpha=0.8)
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/order_distribution.png", dpi=150)
plt.show()
# Interpretation: The distribution is strongly right-skewed: most
# orders are small (a few hundred dollars), with a long thin tail of
# large orders reaching several thousand dollars, plus a small group
# of negative bars on the left - the returns kept from Lab 14. The
# typical order is modest; total revenue depends on a minority of
# big orders.

# --- Seaborn check: same category story, stats-aware defaults ---
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="product_category", y="revenue", estimator="sum", errorbar=None)
plt.title("Total Revenue by Product Category (Seaborn)", fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/revenue_by_category_seaborn.png", dpi=150)
plt.show()

print("Charts saved to charts/")
