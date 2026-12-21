"""Slab 1 - Task 1: Pandas CSV analysis + Matplotlib visualizations.

Run:
    python make_sample_data.py   (once, generates the sample CSV)
    python analysis.py
Reads data/sales_data.csv, prints an analysis report, and writes
bar-chart, scatter-plot, and heatmap images into output/.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

base = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base, "data", "sales_data.csv")
out_dir = os.path.join(base, "output")
os.makedirs(out_dir, exist_ok=True)

df = pd.read_csv(csv_path, parse_dates=["Date"])
print(df.head())
print(f"\nLoaded {len(df)} rows, {len(df.columns)} columns")

# ---------------- Basic statistics ----------------
print("\n===== BASIC STATISTICS =====")
print(df[["Units", "Unit_Price", "Revenue", "Customer_Rating"]].describe().round(2))
print(f"\nAverage Unit_Price: {df['Unit_Price'].mean():.2f}")
print(f"Average Revenue (per transaction): {df['Revenue'].mean():.2f}")
print(f"Total Revenue: {df['Revenue'].sum():,.2f}")

# ---------------- Bar chart: revenue by category ----------------
cat = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(cat.index, cat.values, color=["#4C72B0", "#DD8452", "#55A868"])
ax.set_title("Total Revenue by Product Category")
ax.set_ylabel("Revenue ($)")
ax.set_xlabel("Category")
ax.grid(axis="y", alpha=0.3)
for b, v in zip(bars, cat.values):
    ax.text(b.get_x() + b.get_width() / 2, v, f"{v:,.0f}", ha="center", va="bottom", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "bar_chart_revenue_by_category.png"), dpi=150)
plt.close(fig)

# ---------------- Scatter: unit price vs rating ----------------
fig, ax = plt.subplots(figsize=(8, 5))
scatter = ax.scatter(df["Unit_Price"], df["Customer_Rating"],
                     c=df["Revenue"], cmap="viridis", alpha=0.6, s=25)
ax.set_title("Unit Price vs Customer Rating (colour = revenue)")
ax.set_xlabel("Unit Price ($)")
ax.set_ylabel("Customer Rating")
fig.colorbar(scatter, ax=ax, label="Revenue ($)")
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "scatter_price_vs_rating.png"), dpi=150)
plt.close(fig)

# ---------------- Heatmap: revenue matrix category x region ----------------
pivot = df.pivot_table(values="Revenue", index="Category", columns="Region", aggfunc="sum")
fig, ax = plt.subplots(figsize=(8, 5))
im = ax.imshow(pivot.values, cmap="YlOrRd", aspect="auto")
ax.set_xticks(range(len(pivot.columns)), pivot.columns)
ax.set_yticks(range(len(pivot.index)), pivot.index)
for i in range(pivot.shape[0]):
    for j in range(pivot.shape[1]):
        v = pivot.values[i, j]
        ax.text(j, i, f"{v:,.0f}", ha="center", va="center",
                color="white" if v > pivot.values.max() * 0.55 else "black", fontsize=9)
ax.set_title("Revenue Heatmap: Category x Region")
fig.colorbar(im, ax=ax, label="Revenue ($)")
fig.tight_layout()
fig.savefig(os.path.join(out_dir, "heatmap_category_region.png"), dpi=150)
plt.close(fig)

# ---------------- Insights ----------------
top_product = df.groupby("Product")["Revenue"].sum().idxmax()
top_region = df.groupby("Region")["Revenue"].sum().idxmax()
corr = df["Unit_Price"].corr(df["Customer_Rating"])
print("\n===== INSIGHTS =====")
print(f"- Top revenue-earning product: {top_product}")
print(f"- Best-performing region: {top_region}")
print(f"- Highest-earning category: {cat.index[0]} (${cat.values[0]:,.0f})")
print(f"- Correlation between unit price and customer rating: {corr:.2f}")
print(f"- Highest-grossing single transaction: ${df['Revenue'].max():,.2f}")
print(f"\nCharts saved to: {out_dir}")
