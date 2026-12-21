import random
from datetime import date, timedelta
import csv
import os

random.seed(42)

base = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(base, "data", "sales_data.csv")

products = {
    "Laptop": ("Electronics", 750, 1500),
    "Smartphone": ("Electronics", 300, 900),
    "Headphones": ("Electronics", 25, 150),
    "Smart TV": ("Electronics", 400, 1200),
    "Coffee Maker": ("Home & Kitchen", 40, 120),
    "Blender": ("Home & Kitchen", 30, 90),
    "Vacuum Cleaner": ("Home & Kitchen", 120, 350),
    "Desk Lamp": ("Home & Kitchen", 15, 60),
    "Office Chair": ("Furniture", 150, 500),
    "Standing Desk": ("Furniture", 300, 800),
    "Bookshelf": ("Furniture", 80, 250),
}
regions = ["North", "South", "East", "West", "Central"]

rows = []
start = date(2026, 10, 1)
for _ in range(300):
    name, (cat, lo, hi) = random.choice(list(products.items()))
    units = random.randint(1, 20)
    price = round(random.uniform(lo, hi), 2)
    rows.append({
        "Date": (start + timedelta(days=random.randint(0, 90))).isoformat(),
        "Product": name,
        "Category": cat,
        "Region": random.choice(regions),
        "Units": units,
        "Unit_Price": price,
        "Revenue": round(units * price, 2),
        "Customer_Rating": round(random.uniform(2.0, 5.0), 1),
    })

with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["Date", "Product", "Category", "Region", "Units", "Unit_Price", "Revenue", "Customer_Rating"])
    w.writeheader()
    w.writerows(rows)

print(f"Wrote {len(rows)} rows to {out}")
