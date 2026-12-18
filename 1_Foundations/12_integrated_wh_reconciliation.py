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
"""
| Rule | Requirement |
Master inventory scope > Opening inventory defines the recognized SKU population |
Opening inventory > Must be numeric and non-negative |
Received quantities > Must be numeric and non-negative |
Dispatched quantities > Must be numeric and non-negative |
Absent movement record > Represents zero movement |
Invalid movement record > Must not be treated as an absent movement |
Missing physical count > Requires investigation |
Negative expected inventory > Requires investigation |
Unrecognized SKU > Must be separately reported |
Invalid source record > Affected SKU cannot enter successful reconciliation |

"""

# 🚛 Stage 1: Ingestion and inspection 🏗️

print(f"\n🚛 Stage 1: Ingestion and inspection 🏗️\n")
opening_stock = opening_inventory.copy()
opening_stock = pd.Series(opening_stock)
opening_stock_index = opening_stock.index
opening_stock_count = opening_stock.size
opening_stock_dtype = opening_stock.dtype
op_stock_dup_mask = opening_stock.index.duplicated(keep=False)
opening_stock_dup = opening_stock.loc[op_stock_dup_mask].sum()
print(f"\nopening stock")
print(opening_stock_index)
print(opening_stock_count)
print(opening_stock_dtype)
print(opening_stock_dup)

inbound_stock = stock_received.copy()
inbound_stock = pd.Series(inbound_stock)
inbound_stock_index = inbound_stock.index
inbound_stock_count = inbound_stock.size
inbound_stock_dtype = inbound_stock.dtype
inb_stock_dup_mask = inbound_stock.index.duplicated(keep=False)
inb_stock_dup = inbound_stock.loc[inb_stock_dup_mask].sum()
print(f"\ninbound stock")
print(inbound_stock_index)
print(inbound_stock_count)
print(inbound_stock_dtype)
print(inb_stock_dup)

shipped_stock = stock_dispatched.copy()
shipped_stock = pd.Series(shipped_stock)
shipped_stock_index = shipped_stock.index
shipped_stock_count = shipped_stock.size
shipped_stock_dtype = shipped_stock.dtype
shp_stock_dup_mask = shipped_stock.index.duplicated(keep=False)
shp_stock_dup = shipped_stock.loc[shp_stock_dup_mask].sum()
print(f"\nshipped stock")
print(shipped_stock_index)
print(shipped_stock_count)
print(shipped_stock_dtype)
print(shp_stock_dup)

stocktake = physical_inventory.copy()
stocktake = pd.Series(stocktake)
stocktake_index = stocktake.index
stocktake_count = stocktake.size
stocktake_dtype = stocktake.dtype
stocktake_dup_mask = stocktake.index.duplicated(keep=False)
stocktake_duplicates = stocktake.loc[stocktake_dup_mask].sum()
print(f"\nstocktake")
print(stocktake_index)
print(stocktake_count)
print(stocktake_dtype)
print(stocktake_duplicates)


# Stage 2: 💱 Conversion and validation ✅

print(f"\nStage 2: 💱 Conversion and validation ✅\n")
# opening stock conversion
normalized = opening_stock.astype("string").str.strip()
numeric_op_stock = pd.to_numeric(normalized, errors="coerce")
cnv_opening_stock = numeric_op_stock.astype("Int64")

# opening stock validation
is_opn_stock_valid = cnv_opening_stock.notna() & (cnv_opening_stock >= 0)
valid_open_stock = cnv_opening_stock.loc[is_opn_stock_valid]
print("✔️ valid opening stock")
print(valid_open_stock)
invalid_open_stock = cnv_opening_stock.loc[~is_opn_stock_valid]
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
aligned_inb_stock = valid_inb_stock.reindex(valid_open_stock.index)
is_missing_inb_stock = ~valid_open_stock.index.isin(valid_inb_stock.index)
final_inb_stock = aligned_inb_stock.where(~is_missing_inb_stock, 0)
print("final aligned inbound stock")
print(final_inb_stock)

# shipped stock alignment
aligned_shipped_stock = valid_shipped_stock.reindex(valid_inb_stock.index)
is_missing_shp_stock = ~valid_inb_stock.index.isin(valid_shipped_stock.index)
final_shipped_stock = aligned_shipped_stock.where(~is_missing_shp_stock, 0)
print(f"\nfinal aligned shipped stock")
print(final_shipped_stock)

# stocktake alignment
aligned_stocktake = valid_stocktake.reindex(valid_shipped_stock.index)
is_missing_stocktake = ~valid_shipped_stock.index.isin(valid_stocktake.index)
final_stocktake = aligned_stocktake.where(~is_missing_stocktake, 0)
print(f"\nfinal aligned stocktake")
print(final_stocktake)


# Stage 4: 🔃 Transformation ➕➖
print(f"\n🔃 Transformation ➕➖\n")

# Opening inventory + Received - Dispatched
expected_closing_inventory = valid_open_stock + valid_inb_stock - valid_shipped_stock
print(f"\nexpected closing inventory")
print(expected_closing_inventory)
reconciled_stock = expected_closing_inventory.loc[expected_closing_inventory.notna()]
unreconciled_stock = expected_closing_inventory.loc[expected_closing_inventory.isna()]

# Physical inventory - Expected closing inventory
inventory_variance = (valid_stocktake - expected_closing_inventory).abs()
inv_var = inventory_variance.notna()
stock_variance = inventory_variance.loc[inv_var]
print(f"\ninventory variance")
print(stock_variance)


# Stage 5: Classification
def variance_class(value):
    # i included = 20 for variability purposes for learning
    if value >= 20:
        return "critical discrepancy"

    elif value >= 6:
        return "moderate discrepancy"

    elif value >= 1:
        return "minor discrepancy"

    elif value == 0:
        return "matched"


classification = stock_variance.apply(variance_class)
print(f"\nclassification")
print(classification)


# Stage 5: ➕ Investigation summary ⛑️
print(f"\n➕ Investigation summary ⛑️ \n")
recognised_sku = expected_closing_inventory.size
reconciled_sku = reconciled_stock.size
unreconciled_sku = unreconciled_stock.size
summary_metrics_count = classification.value_counts()
print(f"recognised sku: {recognised_sku}")
print(f"reconciled sku: {reconciled_sku}")
print(f"unreconciled sku: {unreconciled_sku}")
print(f"\nclasses counts")
print(summary_metrics_count)
