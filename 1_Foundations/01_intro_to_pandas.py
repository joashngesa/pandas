import pandas as pd

inventory = [
    {"product_id": "P001", "warehouse": "Calgary", "quantity": 120, "unit_cost": 15.50},
    {"product_id": "P002", "warehouse": "Edmonton", "quantity": 85, "unit_cost": 22.00},
    {"product_id": "P003", "warehouse": "Calgary", "quantity": 200, "unit_cost": 8.75},
]


df = pd.DataFrame(inventory)


print("Original Python structure:")
print(type(inventory))

print("\nPandas structure:")
print(type(df))

print("\nInventory DataFrame:")
print(df)

print("\nDataFrame shape:")
print(df.shape)

print("\nDataFrame dimensions:")
print(df.ndim)

print("\nDataFrame columns:")
print(df.columns)

print("\nDataFrame index:")
print(f"{df.index}\n")

# 👩🏾‍🏫 illustration 2
quantity_series = df["quantity"]

print("\nIllustration 2")
print(f"\n{quantity_series}")

print(type(quantity_series))

print(quantity_series.ndim)

print(quantity_series.shape)

# 👩🏾‍🏫 Illustration 3
print("\nIllustration 3")
quantity_df = df[["quantity"]]

print(f"\n Illsutration 3")
print(quantity_df)

print(type(quantity_df))

print(quantity_df.ndim)

print(quantity_df.shape)


# 👩🏾‍🏫Illustration 4
df["inventory_value"] = df["quantity"] * df["unit_cost"]

print("\nIllustration 4")
print(df)
print(df.shape)
