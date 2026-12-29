import pandas as pd


def transform_inventory(valid_data: pd.DataFrame):

    valid = valid_data.copy()

    # inventory_value
    valid["stock_value"] = valid["stock_on_hand"] * valid["unit_cost"]

    # available stock
    valid["available_stock"] = (
        valid["stock_on_hand"] - valid["reserved_stock"] - valid["damaged_stock"]
    )

    # available inventory value
    valid["available_stock_value"] = valid["available_stock"] * valid["unit_cost"]

    # damaged inventory value
    valid["damaged_stock_value"] = valid["damaged_stock"] * valid["unit_cost"]

    return valid
