import pandas as pd
from tabulate import tabulate

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"

print(f"\n⏳ Data quality reconnaissance")
print(f"⏳ Business rules\n")

raw = pd.read_csv(input_path)
df = pd.DataFrame(raw)
print(df)
print(tabulate(df, headers="keys", tablefmt="grid"))

records_received = len(df)
missing_cells = int(df.isna().sum().sum())
missing_mask = df.isna().any(axis=1)
missing_data = df.loc[missing_mask]
missing_data_idx = missing_data.index
missing_data_list = missing_data_idx.to_list()
duplicate_record = int(df.duplicated().sum())
dup_keys_mask = df.duplicated(keep=False)
dup_keys = df.loc[dup_keys_mask]
dup_keys_idx = dup_keys.index
dup_idx_list = dup_keys_idx.to_list()


# business violations
# stock on hand validation count
inv_stock_oh_mask = df["stock_on_hand"] < 0
inv_stock_oh = df.loc[inv_stock_oh_mask]
negative_stocks = len(inv_stock_oh)

# reserved stock validation count
inv_reserved_stock_mask = df["reserved_stock"] < 0
inv_reserved_stock = df.loc[inv_reserved_stock_mask]
inv_res_stock_count = len(inv_reserved_stock)

# damaged stock validation count
inv_damaged_stock_mask = df["damaged_stock"] < 0
inv_damaged_stock = df.loc[inv_damaged_stock_mask]
inv_damaged_stock_count = len(inv_damaged_stock)

# reserved_stock + damaged_stock > stock_on_hand
combined = df["reserved_stock"] + df["damaged_stock"]
stock_check = df["stock_on_hand"] < combined
under_stock = df.loc[stock_check]
under_stock_count = len(under_stock)

# unit cost validation count
inv_unit_cost_mask = df["unit_cost"].isna() | df["unit_cost"] <= 0
inv_unit_cost = df.loc[inv_unit_cost_mask]
inv_unit_cost_count = len(inv_unit_cost)

# reorder point validation count
inv_reorder_pnt_mask = df["reorder_point"] < 0
inv_reorder_pnt = df.loc[inv_reorder_pnt_mask]
inv_reorder_pnt_count = len(inv_reorder_pnt)

violations = (
    inv_stock_oh_mask
    | inv_reserved_stock_mask
    | inv_damaged_stock_mask
    | inv_reserved_stock_mask
    | stock_check
    | inv_unit_cost_mask
    | inv_reserved_stock_mask
)
invalids_biz = df.loc[violations]
invalid_count = len(invalids_biz)
print(f"invalid table from business requirements: {invalid_count}")
print(invalids_biz)

record_pct = (
    round((invalid_count / records_received) * 100.0, 2) if records_received else 0.0
)
print(f"\n")

biz_rule_violations = (
    missing_cells
    + negative_stocks
    + inv_res_stock_count
    + inv_damaged_stock_count
    + under_stock_count
    + inv_unit_cost_count
    + inv_reorder_pnt_count
)

data_quality_reconnaissance = [
    ("Records received", records_received),
    ("Missing cells", missing_cells),
    ("Records with missing data", missing_data_list),
    ("Excess exact duplicates", duplicate_record),
    ("Records with duplicate keys", dup_idx_list),
    ("Business rules violations", biz_rule_violations),
    ("Distinct affected records", invalid_count),
    ("Affected record percentage", record_pct),
]

print(
    tabulate(data_quality_reconnaissance, headers=["metric", "value"], tablefmt="grid")
)
