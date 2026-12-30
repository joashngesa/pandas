import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_VARIABLE = BASE_DIR / ".env.config"

load_dotenv(ENV_VARIABLE)


def get_environment_variable(VARIABLE_NAME):

    variable = os.getenv(VARIABLE_NAME)

    if variable is None or variable.strip() == "":
        raise ValueError(f"{VARIABLE_NAME} is not found in .env.config file")

    return variable


INPUT_FOLDER = BASE_DIR / get_environment_variable("INPUT_FOLDER")
OUTPUT_FOLDER = BASE_DIR / get_environment_variable("OUTPUT_FOLDER")

REQUIRED_COLUMNS = [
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
