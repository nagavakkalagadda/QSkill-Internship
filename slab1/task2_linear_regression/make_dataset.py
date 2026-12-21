"""Generates a realistic house-price dataset (Kaggle-style) so the model can be
trained without a Kaggle account. To swap in a real Kaggle dataset, download
e.g. 'House Prices Prediction' (HDF/CSV), keep the same column names listed in
README.md, and put it in data/house_prices.csv.
"""
import os

import numpy as np
import pandas as pd

random_state = 7
np.random.seed(random_state)
n = 1000
base = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(base, "data", "house_prices.csv")

locations = ["Urban", "Suburban", "Rural"]
loc_effect = {"Urban": 1.35, "Suburban": 1.0, "Rural": 0.8}

rooms = np.random.randint(1, 7, n)
size_sqft = rooms * np.random.randint(280, 420, n) + np.random.randint(0, 150, n)
age_years = np.random.randint(0, 50, n)
garage = np.random.randint(0, 3, n)
location = np.random.choice(locations, n)

base_price = 30000 + size_sqft * 185 + rooms * 4000 + garage * 12000 - age_years * 600
base_price = base_price.astype(float) * np.array([loc_effect[l] for l in location])
noise = np.random.normal(0, 12000, n)
price = np.round(np.maximum(base_price + noise, 15000), 2)

df = pd.DataFrame({
    "NumRooms": rooms,
    "Size_sqft": size_sqft,
    "Age_years": age_years,
    "Garage": garage,
    "Location": location,
    "Price": price,
})
df.to_csv(out, index=False)
print(f"Wrote {n} rows to {out}")
