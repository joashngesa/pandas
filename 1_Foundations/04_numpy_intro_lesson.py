import numpy as np

# 📜 ILLUSTRATION 1
"""
🏗️ Warehouse inventory valuation
Business scenario
A regional distribution company operates four warehouses stocking three
product categories.

Management requires inventory valuation by warehouse, by product and across
the entire organization.
"""

inventory = np.array([[120, 85, 200], [95, 150, 75], [180, 60, 110], [75, 120, 90]])

unit_cost = np.array([10.50, 20.00, 5.00])

initial_shape = inventory.shape

inventory_value = inventory * unit_cost

warehouse_totals = inventory_value.sum(axis=1)

product_totals = inventory_value.sum(axis=0)

enterprise_total = inventory_value.sum()


print("...")
print("📜 ILLUSTRATION 1\n")
print("Inventory quantities:")
print(inventory)

print("\nInventory valuation:")
print(inventory_value)

print("\nWarehouse totals:")
print(warehouse_totals)

print("\nProduct totals:")
print(product_totals)

print("\nEnterprise total:")
print(enterprise_total)

print("\nShape reconciliation:")
print(initial_shape == inventory_value.shape)

print("\nAggregation reconciliation:")
print(np.isclose(warehouse_totals.sum(), enterprise_total))
print(np.isclose(product_totals.sum(), enterprise_total))


# 📜 ILLUSTRATION 2
"""
📦 Inventory validation and quarantine
An inventory system has produced stock quantities that require validation
before business classification.

Valid quantities must be between 0 and 500 inclusive.
"""

import numpy as np

quantity = np.array([120, -15, 85, 600, 0, 200, 450, -8, 320, 500])

input_count = quantity.size

valid_mask = (quantity >= 0) & (quantity <= 500)

valid = quantity[valid_mask]

invalid = quantity[~valid_mask]

stock_status = np.where(valid >= 100, "SUFFICIENT", "LOW_STOCK")

print("\n📜 ILLUSTRATION 2\n")
print("Valid quantities:")
print(valid)

print("\nInvalid quantities:")
print(invalid)

print("\nStock classifications:")
print(stock_status)

print("\nProcessing metrics:")

print(f"Input count: {input_count}")
print(f"Valid count: {valid.size}")
print(f"Invalid count: {invalid.size}")

print(f"Reconciliation passed: " f"{input_count == valid.size + invalid.size}")
