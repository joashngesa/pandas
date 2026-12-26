import numpy as np
import pandas as pd
from tabulate import tabulate

# Drill 03: Comparing 3 processing models
print("\n💻 Pandas Drills 3\n")
"""
Business scenario
The inventory department wants to examine how different Python data
structures behave when performing equivalent arithmetic operations.
"""
stock_quantity = [45, 120, 80, 250, 65, 180]

r01 = stock_quantity * 3
print("stock quantity * 3")
print(r01)
print(f"\nlist of comprehension multiplication")

r02 = [value * 3 for value in stock_quantity]
print(r02)

stock_quantity_np = np.array(stock_quantity)
stock_quantity_by_3 = stock_quantity_np * 3

ps_stock_qt = pd.Series(stock_quantity)
ps_stock_qt_by_3 = ps_stock_qt * 3

# Numpy array by three value display
print("stock_quantity 3 display")
print(stock_quantity_by_3)
print("stock_quantity_by_3 type")
print(type(stock_quantity_by_3))
print("stock_quantity_by_3 shape")
print(stock_quantity_by_3.shape)

# Numpy array by three value display
print("\npandas series stock_quantity 3 display")
print(ps_stock_qt_by_3)
print("ps_stock_quantity_by_3 type")
print(type(ps_stock_qt_by_3))
print("ps_stock_quantity_by_3 shape")
print(ps_stock_qt_by_3.shape)


# Drill 04: Business transformation
print("\n💻 Pandas Drills 4\n")
"""
Business scenario
The procurement department wants to determine the total purchase
cost associated with each purchase order.
"""
purchase_orders = [
    {
        "po_id": "PO-1001",
        "supplier_id": "S101",
        "quantity": 150,
        "unit_cost": 12.50,
        "freight_cost": 85.00,
    },
    {
        "po_id": "PO-1002",
        "supplier_id": "S103",
        "quantity": 280,
        "unit_cost": 8.75,
        "freight_cost": 120.00,
    },
    {
        "po_id": "PO-1003",
        "supplier_id": "S102",
        "quantity": 95,
        "unit_cost": 32.00,
        "freight_cost": 95.00,
    },
    {
        "po_id": "PO-1004",
        "supplier_id": "S101",
        "quantity": 410,
        "unit_cost": 6.80,
        "freight_cost": 155.00,
    },
    {
        "po_id": "PO-1005",
        "supplier_id": "S105",
        "quantity": 175,
        "unit_cost": 19.50,
        "freight_cost": 110.00,
    },
]

df_po = pd.DataFrame(purchase_orders)

print(df_po)
print("purchase order initial shape")

df_po["merchansdise_cost"] = df_po["quantity"] * df_po["unit_cost"]
df_po["tot_purchase_cost"] = df_po["merchansdise_cost"] + df_po["freight_cost"]

initial_rows, initial_columns = df_po.shape
print(f"initial rows: {initial_rows}")
print(f"initial columns: {initial_columns}")


# transformation without record processing loops
def transform_purchase_order(po):
    transformed_po = []

    for value in po:

        buy = value.copy()
        buy["merchandise_cost"] = buy["quantity"] * buy["unit_cost"]
        buy["tot_purchase_cost"] = buy["merchandise_cost"] + buy["freight_cost"]
        transformed_po.append(buy)

    print("transformation without record processing loops")
    print(tabulate(transformed_po, headers="keys", tablefmt="grid"))
    return transformed_po


manual_trf_po = transform_purchase_order(purchase_orders)
transformed = pd.DataFrame(manual_trf_po)
final_rows, final_columns = transformed.shape

print(f"final rows: {final_rows}")
print(f"final columns: {final_columns}")

if initial_rows == final_rows:
    print("\n✅ record count reconciliation passed")

else:
    print("❌ record count reconciliation failed")

columns_added = final_columns - initial_columns
print(f"columns added: {columns_added}")
