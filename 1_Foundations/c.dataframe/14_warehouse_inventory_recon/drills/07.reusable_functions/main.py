from tabulate import tabulate
from pathlib import Path

from src.config import INPUT_PATH
from src.config import INSPECTION_COLUMNS
from src.config import STATS_COLUMNS
from src.config import VALID_COLUMNS
from src.config import INVALID_COLUMNS
from src.config import TRANSFORMED_COLUMNS
from src.config import OUTPUT_PATH

from src.ingestion import read_stock_file
from src.inspection import inspect_file_structure
from src.quality import inspect_missing_values
from src.transformation import transform_inventory
from src.output import write_dataframe

# ingestion
raw = read_stock_file(INPUT_PATH)

# inspection
inspection, file_info = inspect_file_structure(raw)

# validation
valid, invalid = inspect_missing_values(raw)

# transformation
transformed = transform_inventory(valid)

# writing output
write_dataframe(
    inspection, OUTPUT_PATH / "stock_inspection.csv", output_columns=INSPECTION_COLUMNS
)
write_dataframe(
    file_info, OUTPUT_PATH / "inventory_info.csv", output_columns=STATS_COLUMNS
)
write_dataframe(valid, OUTPUT_PATH / "stock_valid.csv", output_columns=VALID_COLUMNS)
write_dataframe(
    invalid, OUTPUT_PATH / "stock_invalid.csv", output_columns=INVALID_COLUMNS
)
write_dataframe(transformed, OUTPUT_PATH / "stock_transformed.csv", TRANSFORMED_COLUMNS)

print(f"\n🏗️ mini_pipeline commencing now ..\n")

print(f"\n🔎 inspection result")
print(tabulate(inspection, headers=["metric", "value"], tablefmt="grid"))
print(f"\n📊file statistical information")
print(tabulate(file_info, headers="keys", tablefmt="grid"))

print(f"\n🚫 invalid records🚫")
print(tabulate(invalid, headers="keys", tablefmt="grid"))
print(f"\n ✅ valid records ✅")
print(tabulate(valid, headers="keys", tablefmt="grid"))

print(f"\n 💱 transformed records 💱")
print(tabulate(transformed, headers="keys", tablefmt="grid"))
