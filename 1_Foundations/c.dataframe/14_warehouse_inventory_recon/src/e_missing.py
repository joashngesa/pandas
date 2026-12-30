import pandas as pd


def check_missing_data(
    df_data: pd.DataFrame, required_columns: list[str] | None = None
):

    columns = required_columns if required_columns is not None else df_data.columns

    missing_columns = [field for field in columns if field not in df_data.columns]

    if missing_columns:

        raise KeyError(f"columns not found in data, {missing_columns}")

    missing_mask = df_data[columns].isna().all(axis=1)
    missing_records = df_data.loc[missing_mask]

    return missing_records
