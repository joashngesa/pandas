from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RECON_ROOT = Path(__file__).resolve().parents[3]

INPUT_PATH = RECON_ROOT / "data" / "raw" / "warehouse_inventory_snapshot.csv"
OUTPUT_PATH = BASE_DIR / "output"


INSPECTION_COLUMNS = ["metric", "value"]

STATS_COLUMNS = [
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "unit_cost",
]

VALID_COLUMNS = [
    "snapshot_date",
    "warehouse_id",
    "product_id",
    "category",
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "unit_cost",
    "supplier_id",
]

INVALID_COLUMNS = [
    "snapshot_date",
    "warehouse_id",
    "product_id",
    "category",
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "unit_cost",
    "supplier_id",
]

TRANSFORMED_COLUMNS = [
    "snapshot_date",
    "warehouse_id",
    "product_id",
    "category",
    "stock_on_hand",
    "reserved_stock",
    "damaged_stock",
    "reorder_point",
    "unit_cost",
    "supplier_id",
    "stock_value",
    "available_stock",
    "available_stock_value",
    "damaged_stock_value",
]
