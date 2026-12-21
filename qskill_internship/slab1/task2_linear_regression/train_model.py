"""Slab 1 - Task 2: Linear regression for house-price prediction.

Run:
    python make_dataset.py   (once, generates the CSV)
    python train_model.py

Trains a linear regression model on features (rooms, size, age, garage,
location) and reports MAE / RMSE / R^2, then saves the trained model and
prints a few sample predictions.
"""
import os

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

base = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base, "data", "house_prices.csv")

df = pd.read_csv(csv_path)
print(df.head())
print(f"\nLoaded {len(df)} rows. Price range: {df['Price'].min():,.0f} - {df['Price'].max():,.0f}\n")

# Encode the categorical location as one-hot features.
features = df.drop(columns=["Price"])
features = pd.get_dummies(features, columns=["Location"])
target = df["Price"]

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
rmse = float(np.sqrt(mean_squared_error(y_test, pred)))
r2 = r2_score(y_test, pred)

print("===== MODEL EVALUATION (20% hold-out) =====")
print(f"Mean Absolute Error:  {mae:,.2f}")
print(f"Root Mean Sq Error:   {rmse:,.2f}")
print(f"R^2 score:            {r2:.4f}")
print("\nCoefficient magnitudes (feature importance proxy):")
coefs = pd.Series(model.coef_, index=features.columns).abs().sort_values(ascending=False)
for name, val in coefs.abs().sort_values(ascending=False).items():
    if val > 0:
        print(f"  {name:<14} {val:,.2f}")

model_path = os.path.join(base, "house_price_model.joblib")
joblib.dump(model, model_path)
print(f"\nModel saved to {model_path}")

print("\n===== SAMPLE PREDICTIONS =====")
samples = X_test[:5]
for i in range(5):
    print(f"  Actual {y_test.iloc[i]:>12,.0f}  ->  Predicted {pred[i]:>12,.0f}")
