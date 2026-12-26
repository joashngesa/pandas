import pandas as pd
import numpy as np

"""
Drill 01 — Warehouse inventory inspection
Business scenario

The inventory control department has received stock quantities from
eight distribution warehouses. Before processing the data, the engineering
team must inspect its structure and confirm its suitability.
"""

warehouse_inventory = {
    "WH001": 450,
    "WH002": 125,
    "WH003": 780,
    "WH004": 90,
    "WH005": 320,
    "WH006": 0,
    "WH007": 215,
    "WH008": 640,
}

stock_qt = pd.Series(warehouse_inventory)

stock_index = stock_qt.index
stock_type = stock_qt.dtype
stock_shape = stock_qt.shape
stock_size = stock_qt.size
stock_dim = stock_qt.ndim

print("\nDrill 1\n")
print("stock index")
print(stock_index)
print("stock type")
print(stock_type)
print("stock shape")
print(stock_shape)
print("stock size")
print(stock_size)
print("stock dimension")
print(stock_dim)

unique_index = stock_qt.index.unique()
print(f"\nunique index labels")
print(unique_index)

first_record = stock_qt.head(3)
last_3_records = stock_qt.head(3)

print(f"\nfirst three record")
print(first_record)
print("last three records")
print(last_3_records)

wh004 = stock_qt.loc["WH004"]
print(f"\nWH004")
print(wh004)

fifth_record = stock_qt.iloc[4]
print("fifth record")
print(fifth_record)

np_stock_qt = np.array(stock_qt)
np_stock_qt_type = np_stock_qt.dtype
print("numpy array stock quantity")
print(np_stock_qt_type)

dct_stock_qt = stock_qt.to_dict()
print(f"\ndictionary stock quantity")
print(dct_stock_qt)
