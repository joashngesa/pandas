import numpy as np

print("\n💻 Drill 5: DISTRIBUTION CENTRE ARRAY INSPECTION\n")
# DISTRIBUTION CENTRE ARRAY INSPECTION
"""
🎯 The goal is: construction, dimensions, shape, dtype & structural metrics
"""
warehouse_inventory = [
    [120, 85, 200, 45],
    [95, 150, 75, 180],
    [180, 60, 110, 220],
    [75, 120, 90, 140],
    [200, 175, 65, 100],
]
# Each row represents 1 warehouse & each column represents 1 product
wh_inventory = np.array(warehouse_inventory)
converted = wh_inventory.astype(np.int32)
print(converted)

print("\nconverted table dimension")
print(converted.ndim)
print("\nconverted table shape")
print(converted.shape)
print("\nconverted table type")
print(type(converted))
print("\nconverted table size")
print(converted.size)


warehouse_count, products_count = converted.shape
print("\nwarehouse_count")
print(warehouse_count)
print("products_count")
print(products_count)

inventory_qt = converted[2, :]
print("Inventory quantity of the third warehouse")
print(inventory_qt)

product_qt = converted[:, 1]
print("\nQuantities of the second product across all warehouses")
print(product_qt)

wh_product_combo = converted[0:3, -2:]
print("\nfirst three warehouses & last two products")
print(wh_product_combo)

modified = wh_inventory.astype(np.float64)
m_warehouse_count, m_products_count = modified.shape
if warehouse_count == m_warehouse_count:
    print("\n✅ conversion has not altered the table shape")

else:
    print("❌ table shape is altered after conversion")


# Drill 06: Regional procurement and cost engineering
print("\n💻 Drill 6: DISTRIBUTION CENTRE ARRAY INSPECTION\n")
"""
🎯 Primary focus: Vectorization, broadcasting and reconciliation.

- Each row represents a regional procurement centre. Each column represents a product.
- Freight cost is the total freight charge for each procurement centre, not a charge
per product
"""
purchase_quantity = [
    [150, 280, 95, 410],
    [220, 180, 140, 300],
    [175, 320, 210, 250],
    [190, 145, 185, 420],
]

unit_cost = [12.50, 8.75, 32.00, 6.80]

freight_cost = [[85], [120], [155], [110]]

np_purchase_qt = np.array(purchase_quantity)
np_unit_cost = np.array(unit_cost)
np_freight_cost = np.array(freight_cost)

print("\npurchase_quantity shape")
print(np_purchase_qt.shape)

print("\nunit_cost shape")
print(np_unit_cost.shape)

print("\nfreight_cost shape")
print(np_freight_cost.shape)

print("\npurchase_qt")
print(purchase_quantity)

merchandise_cost = np_purchase_qt * np_unit_cost
print("\nmerchandise cost")
print(merchandise_cost)
print(merchandise_cost.shape)

print("\ntot_merchandise_per_centre")
tot_merchandise_per_centre = merchandise_cost.sum(axis=1)
print(tot_merchandise_per_centre)
print(tot_merchandise_per_centre.shape)

print("\ntot_merchandise_per_product")
tot_merchandise_per_product = merchandise_cost.sum(axis=0)
print(tot_merchandise_per_product)

print("\nenterprise_merchandise_cost")
enterprise_merchandise_cost = merchandise_cost.sum()
print(enterprise_merchandise_cost)

freight_per_centre = np_freight_cost.reshape(-1)

procurement_cost_per_centre = tot_merchandise_per_centre + freight_per_centre

enterprise_procurement_cost = procurement_cost_per_centre.sum()

# Merchandise aggregation reconciliation

product_reconciliation = np.isclose(
    tot_merchandise_per_product.sum(), enterprise_merchandise_cost
)

centre_reconciliation = np.isclose(
    tot_merchandise_per_centre.sum(), enterprise_merchandise_cost
)

# Freight reconciliation

actual_freight = procurement_cost_per_centre - tot_merchandise_per_centre

freight_reconciliation = np.isclose(actual_freight, freight_per_centre).all()

print(f"Procurement cost: {enterprise_procurement_cost}")

print(f"Product reconciliation: {product_reconciliation}")

print(f"Centre reconciliation: {centre_reconciliation}")

print(f"Freight reconciliation: {freight_reconciliation}")

print(f"Procurement cost shape: {procurement_cost_per_centre.shape}")
