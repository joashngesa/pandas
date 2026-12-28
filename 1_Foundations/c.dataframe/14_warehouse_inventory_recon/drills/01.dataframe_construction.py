import pandas as pd
from tabulate import tabulate

# Exercise 1A: Dictionary of lists
inventory_data = {
    "warehouse_id": ["YYC", "YEG", "YQF", "YQL"],
    "product_id": ["P001", "P002", "P003", "P004"],
    "quantity": [120, 85, 200, 60],
    "unit_cost": [15.50, 22.00, 10.75, 35.00],
}
stock_df = pd.DataFrame(inventory_data)
stock_df_shape = stock_df.shape
stock_df_indexes = stock_df.index
stock_df_types = stock_df.dtypes
print(f"\n⏳ Dictionary of lists")
print("inventory data_dataframe")
print(stock_df)
print(f"\ninventory data_dataframe shape")
print(stock_df_shape)
print(f"\ninventory data_dataframe index")
print(stock_df_indexes)
print(f"\ninventory data_dataframe data types")
print(stock_df_types)

# the none values can not directly represent a NaN, supplier_field
# does not remain a integer when a value is missing


# Exercise 1B: List of dictionaries
supplier_records = [
    {
        "supplier_id": "S001",
        "supplier_name": "Northern Electronics",
        "lead_time_days": 7,
    },
    {"supplier_id": "S002", "supplier_name": "Prairie Hardware", "lead_time_days": 4},
    {"supplier_id": "S003", "supplier_name": "Western Packaging", "lead_time_days": 3},
    {"supplier_id": "S004", "supplier_name": "Summit Safety"},
]
supplier_df = pd.DataFrame(supplier_records)
supplier_df_shape = supplier_df.shape
supplier_df_indexes = supplier_df.index
supplier_df_types = supplier_df.dtypes
print(f"\n⏳ List of dictionaries")
print("supplier data_dataframe")
print(supplier_df)
print(f"\nsupplier data_dataframe shape")
print(supplier_df_shape)
print(f"\nsupplier data_dataframe index")
print(supplier_df_indexes)
print(f"\nsupplier data_dataframe data types")
print(supplier_df_types)

# the none values can not directly represent a NaN, supplier_field
# does not remain a integer when a value is missing

# Exercise 1C: List of lists
shipment_records = [
    ["SH001", "YYC", 120, 850.00],
    ["SH002", "YEG", 85, 625.00],
    ["SH003", "YQF", 200, 1200.00],
    ["SH004", "YQL", 60, 420.00],
]

shipment_columns = [
    "shipment_id",
    "warehouse_id",
    "shipment_quantity",
    "transport_cost",
]

shipment_df = pd.DataFrame(shipment_records, columns=shipment_columns)
shipment_df_shape = shipment_df.shape
shipment_df_indexes = shipment_df.index
shipment_df_types = shipment_df.dtypes
print(f"\n⏳ List of lists")
print("shipment data_dataframe")
print(shipment_df)
print(f"\shipment data_dataframe shape")
print(shipment_df_shape)
print(f"\shipment data_dataframe index")
print(shipment_df_indexes)
print(f"\nshipment data_dataframe data types")
print(shipment_df_types)


# Exercise 1D: Pandas series
warehouse_capacity = pd.Series(
    [5000, 4500, 2500, 1800], index=["YYC", "YEG", "YQF", "YQL"]
)

warehouse_occupied = pd.Series(
    [1200, 3200, 3900, 1700], index=["YQL", "YYC", "YEG", "YQF"]
)

wh_capacity_df = pd.DataFrame(warehouse_capacity)
wh_occupied_df = pd.DataFrame(warehouse_occupied)

wh_occupied_df_shape = wh_occupied_df.shape
wh_capacity_df_shape = wh_capacity_df.shape

wh_capacity_df_index = wh_capacity_df.index
wh_occupied_df_index = wh_occupied_df.index

wh_occupied_df_type = wh_occupied_df.dtypes
wh_capacity_df_type = wh_capacity_df.dtypes

print(f"\n⏳ Exercise 1D: Pandas series")
print(f"\nwarehouse capacity dataframe")
print(wh_capacity_df)
print(f"\nwarehouse capacity dataframe shape")
print(wh_capacity_df_shape)
print(f"\warehouse capacity data_dataframe index")
print(wh_capacity_df_index)
print(f"\nwarehouse capacity data types")
print(wh_capacity_df_type)

print(f"\nwarehouse occupied dataframe")
print(wh_occupied_df)
print(f"\nwarehouse occupied dataframe shape")
print(wh_occupied_df_shape)
print(f"\warehouse occupied dataframe index")
print(wh_occupied_df_index)
print(f"\nwarehouse occupied data types")
print(wh_occupied_df_type)

unused_wh_capacity = warehouse_capacity - warehouse_occupied
print(f"\nunused warehouse capacity")
print(unused_wh_capacity)
# the warehouse series will align using the table indexes thus
# calculations will be aligned with their respective indexes

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"
df = pd.read_csv(input_path)
# i decided to use tabulate tp print the table just to test
print(f"\nwarehouse inventory snapshot")
print(tabulate(df, headers="keys", tablefmt="grid"))

# dataframe option
tbl = pd.DataFrame(df)
print(f"\ndataframe table")
print(tbl)
