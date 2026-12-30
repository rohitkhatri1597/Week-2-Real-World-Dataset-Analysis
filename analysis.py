"""Week 2 — Real-World Dataset Analysis Using Python.

Loads the custom Indian Retail & E-Commerce Sales dataset (retail_sales_raw.csv),
cleans missing values and duplicate rows, discovers 3 patterns using filter/sort/groupby,
and exports 2 summary charts to charts/.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# 1. Load raw dataset
raw_df = pd.read_csv("retail_sales_raw.csv")
print(f"Raw dataset shape: {raw_df.shape}")
print(f"Duplicate rows before cleaning: {raw_df.duplicated().sum()}")
print("Missing values before cleaning:")
print(raw_df.isnull().sum()[raw_df.isnull().sum() > 0])

# 2. Clean dataset
df = raw_df.drop_duplicates().reset_index(drop=True)
for col in ["discount_pct", "customer_rating", "shipping_days"]:
    df[col] = df[col].fillna(df[col].median())
df["payment_method"] = df["payment_method"].fillna(df["payment_method"].mode()[0])
df["city"] = df["city"].fillna("Unknown")

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["month_num"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.strftime("%b")
df["gross_sales_inr"] = (df["quantity"] * df["unit_price_inr"]).round(2)
df["net_sales_inr"] = (df["gross_sales_inr"] * (1 - df["discount_pct"] / 100.0)).round(2)

df.to_csv("retail_sales_cleaned.csv", index=False)
print(f"\nCleaned dataset shape: {df.shape}")
print(f"Remaining nulls: {df.isnull().sum().sum()}, Remaining duplicates: {df.duplicated().sum()}")

# 3. Analyze 3 patterns with filter, sort_values, and groupby
cat_summary = (
    df.groupby("category")
    .agg(
        orders=("order_id", "count"),
        units_sold=("quantity", "sum"),
        total_revenue=("net_sales_inr", "sum"),
        avg_order_value=("net_sales_inr", "mean"),
        avg_rating=("customer_rating", "mean"),
    )
    .sort_values("total_revenue", ascending=False)
    .round(2)
)
print("\n=== Pattern 1: Category Performance ===")
print(cat_summary)

high_value = df[df["net_sales_inr"] >= 5000].sort_values("net_sales_inr", ascending=False)
print(f"\nHigh-value orders (>= INR 5,000): {len(high_value)}")

city_summary = (
    df[df["city"] != "Unknown"]
    .groupby("city")
    .agg(orders=("order_id", "count"), total_revenue=("net_sales_inr", "sum"), avg_shipping=("shipping_days", "mean"))
    .sort_values("total_revenue", ascending=False)
    .round(2)
)
print("\n=== Pattern 2: Top Cities & Payment Methods ===")
print(city_summary.head(5))

payment_summary = (
    df.groupby("payment_method")
    .agg(orders=("order_id", "count"), total_revenue=("net_sales_inr", "sum"))
    .sort_values("orders", ascending=False)
    .round(2)
)
print(payment_summary)

monthly_summary = (
    df.groupby(["month_num", "month_name"])
    .agg(orders=("order_id", "count"), total_revenue=("net_sales_inr", "sum"))
    .reset_index()
    .sort_values("month_num")
)
print("\n=== Pattern 3: Monthly Revenue Trend ===")
print(monthly_summary[["month_name", "orders", "total_revenue"]])

# 4. Generate 2 charts
fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), dpi=160)
fig.suptitle("Pattern 1: Category Revenue vs. Units Sold (2026 Retail Sales)", fontsize=14, fontweight="bold", y=1.02)

cat_rev_sorted = cat_summary.sort_values("total_revenue", ascending=True)
top_cat = cat_summary.index[0]
colors_rev = ["#1E88E5" if c != top_cat else "#0D47A1" for c in cat_rev_sorted.index]
bars1 = axes[0].barh(cat_rev_sorted.index, cat_rev_sorted["total_revenue"] / 100000.0, color=colors_rev)
axes[0].set_title("Total Net Revenue (₹ Lakhs)", fontsize=11, fontweight="bold")
axes[0].set_xlabel("Net Revenue (₹ Lakhs)")
for bar in bars1:
    w = bar.get_width()
    axes[0].text(w + 0.15, bar.get_y() + bar.get_height() / 2, f"₹{w:.2f}L", va="center", fontsize=9)
axes[0].set_xlim(0, (cat_rev_sorted["total_revenue"].max() / 100000.0) * 1.25)

cat_units_sorted = cat_summary.sort_values("units_sold", ascending=True)
top_units_cat = cat_summary.sort_values("units_sold", ascending=False).index[0]
colors_units = ["#43A047" if c != top_units_cat else "#1B5E20" for c in cat_units_sorted.index]
bars2 = axes[1].barh(cat_units_sorted.index, cat_units_sorted["units_sold"], color=colors_units)
axes[1].set_title("Total Units Sold", fontsize=11, fontweight="bold")
axes[1].set_xlabel("Units Sold")
for bar in bars2:
    w = bar.get_width()
    axes[1].text(w + 4, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", fontsize=9)
axes[1].set_xlim(0, cat_units_sorted["units_sold"].max() * 1.22)

plt.tight_layout()
plt.savefig("pattern1_category_revenue.png", bbox_inches="tight", dpi=160)
plt.close()

fig, axes = plt.subplots(1, 2, figsize=(13, 5.0), dpi=160, gridspec_kw={"width_ratios": [1.35, 1]})
fig.suptitle("Patterns 2 & 3: Monthly Revenue Trend and Payment Method Share (2026)", fontsize=14, fontweight="bold", y=1.02)

x_months = monthly_summary["month_name"]
y_rev_lakhs = monthly_summary["total_revenue"] / 100000.0
axes[0].plot(x_months, y_rev_lakhs, marker="o", linewidth=2.5, markersize=7, color="#D81B60", label="Monthly Revenue")
axes[0].fill_between(x_months, y_rev_lakhs, color="#F48FB1", alpha=0.22)
axes[0].axvspan(8.5, 11.5, color="#FFF3E0", alpha=0.7, zorder=0, label="Q4 Festive Window")
axes[0].set_title("Monthly Net Revenue Trend (₹ Lakhs)", fontsize=11, fontweight="bold")
axes[0].set_ylabel("Net Revenue (₹ Lakhs)")
axes[0].set_xlabel("Month (2026)")
axes[0].legend(loc="upper left", frameon=True, fontsize=9)

pay_sorted = payment_summary.sort_values("orders", ascending=True)
top_pay = payment_summary.index[0]
pay_colors = ["#7E57C2" if p != top_pay else "#4527A0" for p in pay_sorted.index]
bars_p = axes[1].barh(pay_sorted.index, pay_sorted["orders"], color=pay_colors)
axes[1].set_title("Orders by Payment Method", fontsize=11, fontweight="bold")
axes[1].set_xlabel("Number of Orders")
for bar in bars_p:
    w = bar.get_width()
    pct = (w / len(df)) * 100
    axes[1].text(w + 3, bar.get_y() + bar.get_height() / 2, f"{int(w)} ({pct:.1f}%)", va="center", fontsize=8.5)
axes[1].set_xlim(0, pay_sorted["orders"].max() * 1.32)

plt.tight_layout()
plt.savefig("pattern2_monthly_payment_trends.png", bbox_inches="tight", dpi=160)
plt.close()

print("\nDone! Charts saved in current directory.")
