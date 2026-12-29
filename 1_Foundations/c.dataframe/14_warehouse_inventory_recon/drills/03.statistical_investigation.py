import pandas as pd
from tabulate import tabulate

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"

print(f"\n⏳ statistical investigation")
print(f"⏳ Part A: Categorical investigaton\n")
raw_input = pd.read_csv(input_path)
raw_df = pd.DataFrame(raw_input)

unique_idx = raw_df.index.unique()
unique_idx_list = unique_idx.to_list()
unique_wh = raw_df["warehouse_id"].unique()
unique_products = raw_df["product_id"].unique()
unq_pdct_count = raw_df["product_id"].nunique()
unq_categories = raw_df["category"].unique()
# task 6 entails unique suppliers, excluding missing identifiers
task = raw_df["supplier_id"].dropna().unique()
task_count = raw_df["supplier_id"].nunique(dropna=True)
# record frequency per warehouse
warehouse = raw_df["warehouse_id"]
wh_frequency = warehouse.value_counts()
category = raw_df["category"]
category_frequency = category.value_counts()
suppliers = raw_df["supplier_id"]
supplier_frequency = suppliers.value_counts()

print(raw_df)
print(f"\n")
print(supplier_frequency)

print(f"⏳ Part B: Numerical investigaton\n")
stat_summ = raw_df.describe()
full_summ = raw_df.describe(include="all")
stockonhand_sum = raw_df["stock_on_hand"].sum()
avg_unit_cost = raw_df["unit_cost"].mean()
avg_unit_cost = avg_unit_cost.round(2)
min_stockonhand = raw_df["stock_on_hand"].min()
max_stockonhand = raw_df["stock_on_hand"].max()
reorder_point_median = raw_df["reorder_point"].median()
std_stockonhand = raw_df["stock_on_hand"].std()
std_stockonhand = std_stockonhand.round(2)
tbl_columns = raw_df.columns
tbl_columns_count = raw_df.count()

print(f"\n📊 full summary")
print(full_summ)
print(f"\n")
print(f"minimum stock_on_hand: {min_stockonhand}")
print(f"maximum stock_on_hand: {max_stockonhand}")
print(f"reorder point median: {reorder_point_median}")
print(f"stock on hand standard deviation: {std_stockonhand}")
print(f"\nnon-missing record count for each column")
print(tbl_columns_count)
print(f"\ntabulated table")
print(tabulate(raw_df, headers="keys", tablefmt="grid"))
