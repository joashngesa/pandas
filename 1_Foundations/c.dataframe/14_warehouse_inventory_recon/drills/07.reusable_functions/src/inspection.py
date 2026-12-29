import pandas as pd


def inspect_file_structure(
    df: pd.DataFrame,
):

    df_rows, df_columns = df.shape
    is_empty = df.empty
    is_idx_unique = df.index.is_unique
    df_count = len(df)
    columns_df = df.columns
    df_columns_list = columns_df.to_list()
    df_memory = df.memory_usage(deep=True).sum()
    df_info = df.describe()

    structureal_inspection = [
        ("record_count", df_count),
        ("is_file_empty", is_empty),
        ("columns_count", df_columns),
        ("unique_dataset", is_idx_unique),
        ("columns_list", df_columns_list),
        ("memory_bytes", df_memory),
    ]

    return structureal_inspection, df_info
