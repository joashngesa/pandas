import pandas as pd
import numpy as np
from tabulate import tabulate

print(f"\n⏳ Axes and dimensional operations")
print(f"\n⏳ Part A: Dimensional calculations\n")

weekly_dispatch_data = {
    "monday": [120, 95, 60, 45],
    "tuesday": [135, 110, 75, 50],
    "wednesday": [150, 105, 65, 55],
    "thursday": [125, 115, 80, 48],
    "friday": [180, 140, 90, 65],
}

warehouses = ["YYC", "YEG", "YQF", "YQL"]

wh_df = pd.DataFrame(weekly_dispatch_data, index=warehouses)
print(tabulate(wh_df, headers="keys", tablefmt="grid"))

# total dispatched per day
tot_daily_dispatched = wh_df.sum()
print(f"\ntotal dispatched units per day")
print(tot_daily_dispatched)

# total dispached units per warehouse
tot_dispatched_wh = wh_df.sum(axis=1)
print(f"\ntotal dispached units per warehouse")
print(tot_dispatched_wh)

# Calculate average dispatched units per day across warehouses
avg_daily_dispatched = wh_df.mean(axis=0)
print(f"\nAverage dispatched units per day across warehouses")
print(avg_daily_dispatched)

# Calculate average daily dispatched units per warehouse
avg_wh_dispatched = wh_df.mean(axis=1)
print(f"\nAverage daily dispatched units per warehouse")
print(avg_wh_dispatched)

# Determine the maximum dispatched quantity for each warehouse
max_wh_dispatched = wh_df.max(axis=1)
print(f"\nMaximum dispatched quantity for each warehouse")
print(max_wh_dispatched)

# Determine the maximum dispatched quantity for each day
max_daily_dispatched = wh_df.max(axis=0)
print(f"\nMaximum dispatched quantity for each day")
print(max_daily_dispatched)

# Calculate total dispatch volume across the entire network
tot_dispatched = wh_df.sum().sum()
print(f"\nTotal dispatch volume across the entire network")
print(tot_dispatched)

# Transpose the original DataFrame
transposed_wh = wh_df.T
print(f"\nTransposed warehouse table")
print(transposed_wh)

# Recalculate warehouse totals from the transposed DataFrame
wh_tot = transposed_wh.sum(axis=0)
print(f"\nTransposed warehouse table warehouse total")
print(wh_tot)


print(f"\n⏳ Part B: Label alignment\n")
weekly_dispatch_targets = pd.Series(
    [300, 400, 750, 600], index=["YQL", "YQF", "YYC", "YEG"]
)

# total dispached units per warehouse
tot_dispatched_wh = wh_df.sum(axis=1)
print(f"\ntotal dispached units per warehouse")
print(tot_dispatched_wh)

# Variance between actual dispatch and target
wh_df["weekly_targets"] = weekly_dispatch_targets
print(f"\n")
print(weekly_dispatch_targets)
variance = tot_dispatched_wh - weekly_dispatch_targets
print(variance)

# Percentage of target achieved
pct_target_achieved = (
    (tot_dispatched_wh / weekly_dispatch_targets)
    .mul(100)
    .where(weekly_dispatch_targets.ne(0))
    .round(2)
)
print(f"\nPercentage of target achieved")
print(pct_target_achieved)

# Remaining dispatch requirement, with no negative remaining quantities
remaining_dispatch_requirement = np.maximum(
    weekly_dispatch_targets - tot_dispatched_wh, 0
)
print(f"\nRemaining dispatch requirement")
print(remaining_dispatch_requirement)

# Create a DataFrame containing targets, actuals, variance and achievement percentage
wh_summary = wh_df.copy().assign(
    total_dispatched=tot_dispatched_wh,
    weekly_target=weekly_dispatch_targets,
    variance=variance,
    pct_target_achieved=pct_target_achieved,
    remaining_dispatch_req=remaining_dispatch_requirement,
)
print(tabulate(wh_summary, headers="keys", tablefmt="grid"))

# before adding the weekly target, you need to minus it from aggregated numbers from the
# original table otherwise you will be subtracting from daily record as opposed to
# weekly record(grain issue)
