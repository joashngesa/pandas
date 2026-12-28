import pandas as pd
import numpy as np
from tabulate import tabulate
from pathlib import Path
from datetime import datetime, UTC

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"
input_path = Path(input_path)

print(f"\n⏳ Column engineering and vectorization")
print(f"⏳ Metadata enrichment\n")

data = pd.read_csv(input_path)
df = pd.DataFrame(data)


# currency column
df["currency"] = "CAD"

# source system column
df["source system"] = "WMS"


# source file
df["source file"] = input_path.name
print(tabulate(df, headers="keys", tablefmt="grid"))

# run_id column
timestamp = datetime.now().strftime("%Y%m%dT%H%M%SZ")
run_id = f"{input_path.stem}_{timestamp}"
df["run_id"] = run_id

# current timestamp column
current = datetime.now().strftime("%Y%m%dT%H%M%SZ")
df["processed_at"] = current


print(f"\n⏳ Business calculations\n")
# available stock column
df["available_stock "] = (
    df["stock_on_hand"] - df["reserved_stock"] - df["damaged_stock"]
)

# inventory value
df["inventory_value"] = df["stock_on_hand"] * df["unit_cost"]

# available inventory value
df["available_stock_value"] = df["available_stock "] * df["unit_cost"]

# damaged inventory value
df["damaged_inventory_value"] = df["damaged_stock"] * df["unit_cost"]

# stock utilization percent
df["stock_util_pct"] = round((df["reserved_stock"] / df["stock_on_hand"]) * 100, 2)

# replenishment gap column
df["replenishment_gap"] = np.maximum(df["reorder_point"] - df["stock_on_hand"], 0)


print(f"\n⏳ Schema Engineering\n")

# Rename warehouse_id to warehouse_code
df = df.rename(columns={"warehouse_id": "warehouse_code"})

# Rename unit_cost to unit_cost_cad
df = df.rename(columns={"unit_cost": "unit_cost_cad"})

# Rename inventory_value to inventory_value_cad
df = df.rename(columns={"inventory_value": "inventory_value_cad"})

# Rename available_inventory_value to available_inventory_value_cad
df = df.rename(columns={"available_stock_value": "available_stock_value_cad"})

# Rename damaged_inventory_value to damaged_inventory_value_cad
df = df.rename(columns={"damaged_inventory_value": "damaged_inventory_value_cad"})


# reorder columns logically
print(tabulate(df, headers="keys", tablefmt="grid"))
df = df.rename(
    columns={
        "warehouse_id": "warehouse_code",
        "unit_cost": "unit_cost_cad",
        "inventory_value": "inventory_value_cad",
        "available_stock_value": "available_stock_value_cad",
        "damaged_inventory_value": "damaged_inventory_value_cad",
    }
)

arranged_columns = [
    "source file",
    "source system",
    "run_id",
    "processed_at",
    "supplier_id",
    "warehouse_code",
    "product_id",
    "snapshot_date",
    "category",
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "currency",
    "unit_cost_cad",
    "inventory_value_cad",
    "available_stock_value_cad",
    "damaged_inventory_value_cad",
    "available_stock_value_cad",
    "stock_util_pct",
    "replenishment_gap",
]

df = df[arranged_columns]


# 	Create a separate DataFrame containing only inventory valuation fields
rearranged_columns = [
    "product_id",
    "snapshot_date",
    "category",
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "currency",
    "unit_cost_cad",
    "inventory_value_cad",
    "available_stock_value_cad",
    "damaged_inventory_value_cad",
    "available_stock_value_cad",
    "stock_util_pct",
    "replenishment_gap",
]
rearranged_df = df[rearranged_columns]
print("rearranged data")
print(tabulate(rearranged_df, headers="keys", tablefmt="grid"))

print(f"\noriginal dataset")
print(tabulate(df, headers="keys", tablefmt="grid"))
