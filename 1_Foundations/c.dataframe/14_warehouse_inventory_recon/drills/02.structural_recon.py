import pandas as pd
from pathlib import Path
from tabulate import tabulate

input_path = "/home/sheigh/engineering_hub/02data_engineering/python_supplychain_lab/python_pandas/1_Foundations/c.dataframe/14_warehouse_inventory_recon/data/raw/warehouse_inventory_snapshot.csv"
record_path = Path(input_path)

raw_df = pd.read_csv(record_path)
df = pd.DataFrame(raw_df)
print(f"\n⏳ structural reconnaissance")
print(df)

first_seven_rec = df.head(8)
last_five_rec = df.tail(5)
sample_rec = df.sample(n=6, random_state=42)
rec_count = len(df)
rows, columns = df.shape
tot_records = df.size
rec_dimension = df.ndim
rec_columns = df.columns
rec_index = df.index
is_rec_empty = df.empty
print(f"\nis the file empty? {is_rec_empty}")
rec_dtype = df.dtypes

rec_info = df.describe(include="all")
print(f"\nrecord description \n")
print(rec_info)
memory_use = df.memory_usage(deep=True).sum()
is_index_unique = df.index.is_unique
unique_idx = df.index.unique()
unique_idx_list = unique_idx.to_list()
unique_column = df.columns.unique()
unique_column_list = unique_column.to_list()
print(f"\n")
print(unique_idx)

output = [
    ("source file", record_path.name),
    ("records received", rows),
    ("columns received", columns),
    ("total cells", tot_records),
    ("dimensions", rec_dimension),
    ("memory bytes", memory_use),
    ("empty dataset", is_rec_empty),
    ("unique dataset", unique_idx_list),
    ("unique column labels", unique_column_list),
]

print(tabulate(output, headers=["metric", "value"], tablefmt="rounded-outline"))
