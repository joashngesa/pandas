import pandas as pd


def inspect_missing_values(input: pd.DataFrame):

    raw = input.copy()

    missing_records_mask = raw.isna().any(axis=1)
    missing_records = raw.loc[missing_records_mask]

    duplicate_records_mask = raw.duplicated(keep=False)

    invalid_mask = missing_records_mask | duplicate_records_mask
    valid_mask = ~invalid_mask

    valid = raw.loc[valid_mask]
    invalid = raw.loc[invalid_mask]

    return valid, invalid
