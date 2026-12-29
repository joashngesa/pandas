from tabulate import tabulate
from pathlib import Path

from src.ingestion import read_stock_file
from src.inspection import inspect_file_structure
from src.quality import inspect_missing_values
from src.transformation import transform_inventory

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"
input_path = Path(input_path)

raw = read_stock_file(input_path)
print(f"\n🏗️ mini_pipeline commencing now ..\n")
print(f"📤 File ingested: {input_path.name}\n")
print(tabulate(raw, headers="keys", tablefmt="grid"))

inspection, file_info = inspect_file_structure(raw)
print(f"\n🔎 inspection result")
print(tabulate(inspection, headers=["metric", "value"], tablefmt="grid"))
print(f"\n📊file statistical information")
print(tabulate(file_info, headers="keys", tablefmt="grid"))

valid, invalid = inspect_missing_values(raw)
print(f"\n🚫 invalid records🚫")
print(tabulate(invalid, headers="keys", tablefmt="grid"))
print(f"\n ✅ valid records ✅")
print(tabulate(valid, headers="keys", tablefmt="grid"))

transformed = transform_inventory(valid)
print(f"\n 💱 transformed records 💱")
print(tabulate(transformed, headers="keys", tablefmt="grid"))
