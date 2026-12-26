import pandas as pd

# Drill 03: Procurement valuation and index alignment
print("\n💻 Drill 3: Procurement valuation and index alignment\n")
"""
🎯 Business scenario

The procurement department receives purchase quantities and supplier unit prices
from separate systems.

The systems do not guarantee identical record ordering or complete product coverage.
"""

purchase_quantities = {
    "SKU001": 120,
    "SKU002": 450,
    "SKU003": 80,
    "SKU004": 300,
    "SKU005": 150,
    "SKU006": 220,
}

unit_prices = {
    "SKU004": 12.50,
    "SKU001": 8.75,
    "SKU006": 15.20,
    "SKU003": 42.00,
    "SKU007": 19.50,
    "SKU002": 3.80,
}
purchase_qt = pd.Series(purchase_quantities)
item_price = pd.Series(unit_prices)

purchase_value = purchase_qt * item_price
print(purchase_value)

print(f"\nIdentify SKUs with prices but no corresponding purchase quantity")
missing_prices = purchase_qt.index.difference(item_price.index)

missing_quantities = item_price.index.difference(purchase_qt.index)

print(f"\nmissing prices")
print(missing_prices)
print(f"\nmissing quantities")
print(missing_quantities)

print(f"\nProduce a valid purchase valuation Series")
valid_purchase_value_mask = purchase_value.notna()
valid_purchase_value = purchase_value.loc[valid_purchase_value_mask]
print(valid_purchase_value)

print(f"\nCalculate total valid purchase value")
tot_valid_purchase = valid_purchase_value.sum()
print(tot_valid_purchase)

print(f"Apply a 7.5% procurement surcharge to valid purchase values.")
final_purchase_value = valid_purchase_value * 1.075
print(final_purchase_value)

print(f"\ndentify the SKU with the highest final purchase value")
highest_sku = final_purchase_value.idxmax()
highest_value = final_purchase_value.max()
print(f"max_sku: {highest_sku} | max_value: {highest_value}")

"""
Replacing missing values with zero might be dangerous as it assigns a zero value
to values that are absent/ erroneous thus affecting analysis aggregation
"""
