import pandas as pd
from pathlib import Path


def read_stock_file(file_path: Path) -> pd.DataFrame:

    raw = pd.read_csv(file_path)
    stock_df = pd.DataFrame(raw)

    return stock_df
