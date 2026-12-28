import pandas as pd
from pathlib import Path

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"


def read_stock_file(file_path: Path) -> pd.DataFrame:

    raw = pd.read_csv(input_path)
    stock_df = pd.DataFrame(raw)

    return stock_df
