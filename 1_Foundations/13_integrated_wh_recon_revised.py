import pandas as pd

# Drill 07: Integrated warehouse inventory reconciliation
print("\n💻 Drill 7: Integrated warehouse inventory reconciliation")
"""
Department: Supply Chain Data Engineering
Client: National Inventory Control Division
🎯 Business scenario
Reconcile inventory movements and identify discrepancies between expected
and physically counted stock.

    🗺️ Inventory map
    Opening inventory system ──────┐
                                │
    Goods receiving system ────────┤
                                ▼
                            Reconciliation
                                ▲
    Dispatch management system ────┤
                                │
    Physical stock count system ───┘
                                │
                                ▼
                        Investigation report
"""
opening_inventory = {
    "SKU001": "450",
    "SKU002": "320",
    "SKU003": "180",
    "SKU004": "600",
    "SKU005": "90",
    "SKU006": "250",
    "SKU007": "130",
    "SKU008": "invalid",
    "SKU009": "500",
    "SKU010": "75",
    "SKU011": "220",
    "SKU012": "340",
}

stock_received = {
    "SKU004": 120,
    "SKU001": 50,
    "SKU006": 80,
    "SKU003": 30,
    "SKU009": 200,
    "SKU005": 40,
    "SKU012": 60,
    "SKU010": -15,
    "SKU013": 100,
}
stock_dispatched = {
    "SKU002": 75,
    "SKU001": 100,
    "SKU004": 180,
    "SKU003": 40,
    "SKU005": 90,
    "SKU007": 150,
    "SKU009": 120,
    "SKU011": 50,
    "SKU012": 100,
    "SKU014": 20,
}
physical_inventory = {
    "SKU001": 395,
    "SKU002": 245,
    "SKU003": 165,
    "SKU004": 530,
    "SKU005": 35,
    "SKU006": 330,
    "SKU007": 0,
    "SKU008": 100,
    "SKU009": 560,
    "SKU010": 60,
    "SKU011": None,
    "SKU012": 300,
    "SKU013": 100,
}

# 🚛 Stage 1: Ingestion and inspection 🏗️

print(f"\n🚛 Stage 1: Ingestion and inspection 🏗️\n")
opening_stock = opening_inventory.copy()
opening_stock = pd.Series(opening_stock, name="opening_inventory")
opening_stock_index = opening_stock.index
opening_stock_count = opening_stock.size
opening_stock_dtype = opening_stock.dtype
op_stock_dup_mask = opening_stock.index.duplicated(keep=False)
dup_op_stock_count = opening_stock.loc[op_stock_dup_mask].size

print(f"\nopening stock")
print(opening_stock_index)
print(opening_stock_count)
print(opening_stock_dtype)
print(f"opening stock duplicate count")
print(dup_op_stock_count)

inbound_stock = stock_received.copy()
inbound_stock = pd.Series(inbound_stock, name="stock received")
inbound_stock_index = inbound_stock.index
inbound_stock_count = inbound_stock.size
inbound_stock_dtype = inbound_stock.dtype
inb_stock_dup_mask = inbound_stock.index.duplicated(keep=False)
dup_inb_stock_count = inbound_stock.loc[inb_stock_dup_mask].size
print(f"\ninbound stock")
print(inbound_stock_index)
print(inbound_stock_count)
print(inbound_stock_dtype)
print(f"inbound duplicate count")
print(dup_inb_stock_count)

shipped_stock = stock_dispatched.copy()
shipped_stock = pd.Series(shipped_stock, name="stock dispatched")
shipped_stock_index = shipped_stock.index
shipped_stock_count = shipped_stock.size
shipped_stock_dtype = shipped_stock.dtype
shp_stock_dup_mask = shipped_stock.index.duplicated(keep=False)
dup_shp_stock_count = shipped_stock.loc[shp_stock_dup_mask].size
print(f"\nshipped stock")
print(shipped_stock_index)
print(shipped_stock_count)
print(shipped_stock_dtype)
print(f"shipped_stock duplicate count")
print(dup_shp_stock_count)

stocktake = physical_inventory.copy()
stocktake = pd.Series(stocktake, name="physical inventory")
stocktake_index = stocktake.index
stocktake_count = stocktake.size
stocktake_dtype = stocktake.dtype
stocktake_dup_mask = stocktake.index.duplicated(keep=False)
dup_stocktake_count = stocktake.loc[stocktake_dup_mask].size
print(f"\nstocktake")
print(stocktake_index)
print(stocktake_count)
print(stocktake_dtype)
print(f"stocktake duplicate count")
print(dup_stocktake_count)


# Stage 2: 💱 Conversion and validation ✅

print(f"\nStage 2: 💱 Conversion and validation ✅\n")
# opening stock conversion
normalized = opening_stock.astype("string").str.strip()
numeric_op_stock = pd.to_numeric(normalized, errors="coerce")
is_missing_records = normalized.isna() | normalized.eq("")
is_conversion_failure = ~is_missing_records & numeric_op_stock.isna()

# opening stock validation
is_opn_stock_valid = ~is_conversion_failure & (numeric_op_stock >= 0)
valid_open_stock = numeric_op_stock.loc[is_opn_stock_valid]
print("✔️ valid opening stock")
print(valid_open_stock)
invalid_open_stock = numeric_op_stock.loc[~is_opn_stock_valid]
print(f"\n❌ invalid opening stock")
print(invalid_open_stock)

# inbound stock validation
is_inb_stk_valid = inbound_stock.notna() & (inbound_stock >= 0)
valid_inb_stock = inbound_stock.loc[is_inb_stk_valid]
invalid_inb_stock = inbound_stock.loc[~is_inb_stk_valid]
print(f"\n✔️ valid inbound stock")
print(valid_inb_stock)
print(f"\n❌ invalid inbound stock")
print(invalid_inb_stock)

# shipped stock validation
is_shp_stk_valid = shipped_stock.notna() & (shipped_stock >= 0)
valid_shipped_stock = shipped_stock.loc[is_shp_stk_valid]
invalid_shipped_stock = shipped_stock.loc[~is_shp_stk_valid]
print(f"\n✔️ valid shipped stock")
print(valid_shipped_stock)
print(f"\n❌ invalid shipped stock")
print(invalid_shipped_stock)

# stocktake validation
is_stocktake_valid = stocktake.notna()
valid_stocktake = stocktake.loc[is_stocktake_valid]
invalid_stocktake = stocktake.loc[~is_stocktake_valid]
print(f"\n✔️ valid stocktake")
print(valid_stocktake)
print(f"\n❌ invalid stocktake")
print(invalid_stocktake)


# Stage 3: 🔛 Index alignment 🟰

# Inbound stock alignment
print(f"\nStage 3: 🔛 Index alignment 🟰\n")
aligned_inb_stock = valid_inb_stock.reindex(opening_stock.index)
is_missing_inb_stock = ~opening_stock.index.isin(inbound_stock.index)
final_inb_stock = aligned_inb_stock.where(~is_missing_inb_stock, 0)
print("final aligned inbound stock")
print(final_inb_stock)

# shipped stock alignment
aligned_shipped_stock = valid_shipped_stock.reindex(opening_stock.index)
is_missing_shp_stock = ~opening_stock.index.isin(shipped_stock.index)
final_shipped_stock = aligned_shipped_stock.where(~is_missing_shp_stock, 0)
print(f"\nfinal aligned shipped stock")
print(final_shipped_stock)

# stocktake alignment
aligned_stocktake = valid_stocktake.reindex(opening_stock.index)
is_missing_stocktake = ~opening_stock.index.isin(stocktake.index)
final_stocktake = aligned_stocktake.where(~is_missing_stocktake, 0)
print(f"\nfinal aligned stocktake")
print(final_stocktake)


# Stage 4: 🔃 Transformation ➕➖

print(f"\n🔃 Transformation ➕➖\n")

# Opening inventory + Received - Dispatched
aligned_opening_stock = valid_open_stock.reindex(opening_stock.index)
expected_closing_inventory = (
    aligned_opening_stock + final_inb_stock - final_shipped_stock
)
print(f"\nexpected closing inventory")
print(expected_closing_inventory)

# Physical inventory - Expected closing inventory
signed_inv_variance = final_stocktake - expected_closing_inventory
absolute_inv_variance = signed_inv_variance.abs()
print(f"\nsigned inventory variance")
print(signed_inv_variance)
print(f"\nabsolute inventory variance")
print(absolute_inv_variance)
eligible_mask = (
    expected_closing_inventory.notna()
    & expected_closing_inventory.ge(0)
    & final_stocktake.notna()
)
reconciled_stock = expected_closing_inventory.loc[eligible_mask]
reconciled_stock_size = reconciled_stock.size

unreconciled_stock = expected_closing_inventory.loc[~eligible_mask]


def variance_class(value):
    # i included = 20 for variability purposes for learning
    if pd.isna(value):
        return "unreconciled"

    elif value > 20:
        return "critical discrepancy"

    elif value >= 6:
        return "moderate discrepancy"

    elif value >= 1:
        return "minor discrepancy"

    elif value == 0:
        return "matched"

    return "unreconciled"


classification = absolute_inv_variance.apply(variance_class)
print(f"\nclassification")
print(classification)


# Stage : ➕ Investigation summary ⛑️

print(f"\n➕ Investigation summary ⛑️ \n")

recognised_population = opening_stock.index.size
source_index = inbound_stock.index.union(shipped_stock.index).union(stocktake.index)
unrecognized_index = source_index.difference(opening_stock.index)
negative_expected_mask = expected_closing_inventory < 0
negative_expected_stock = expected_closing_inventory.loc[negative_expected_mask]
neg_exp_stock_count = negative_expected_stock.size

print(f"\nrecognized index")
print(recognised_population)
print(f"\nunrecognized index")
print(unrecognized_index)
print(f"\nnegative expected intentory count")
print(neg_exp_stock_count)
print(f"\nnegative expected intentory")
print(negative_expected_stock)

assert reconciled_stock.size + unreconciled_stock.size == opening_stock.size

assert classification.value_counts().sum() == opening_stock.size
