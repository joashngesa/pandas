import pandas as pd

# Drill 05: Supplier performance investigation
print("\n💻 Drill 5: Supplier performance investigation\n")
"""
🎯 Business scenario

The procurement analytics team wants to evaluate supplier on-time
delivery performance
"""
supplier_performance = {
    "SUP001": 96.5,
    "SUP002": 88.2,
    "SUP003": 92.4,
    "SUP004": 76.8,
    "SUP005": 96.5,
    "SUP006": 84.1,
    "SUP007": 91.7,
    "SUP008": 65.3,
    "SUP009": 88.2,
    "SUP010": 98.1,
    "SUP011": 72.5,
    "SUP012": 91.7,
}

sup_performance = pd.Series(supplier_performance)
print(f"sup_performance array data type: {sup_performance.dtype}")
avg_performance = sup_performance.mean()
print(f"supplier average performance : {avg_performance}")
median_performance = sup_performance.median()
print(f"median supplier performance: {median_performance}")

supplier_std = sup_performance.std()
print(f"supplier standard deviation: {supplier_std}")

blw_avg_mask = sup_performance < avg_performance
blw_avg_suppliers = sup_performance.loc[blw_avg_mask]
print(f"\nsuppliers performing below the overall average")
print(blw_avg_suppliers)

print(f"\nthree highest and three lowest performing suppliers")
three_highest = sup_performance.nlargest(3)
three_lowest = sup_performance.nsmallest(3)
highest_n_lowest = pd.concat([three_highest, three_lowest])
print(highest_n_lowest)

print(f"\nstandard competition ranks")
ranks = sup_performance.rank(
    method="first",
    ascending=True,
)
print(ranks)

print(f"\ndense competition ranks")
dense_ranks = sup_performance.rank(
    method="dense",
    ascending=True,
)
print(dense_ranks)

"""
❔ Explain the differences caused by tied performance values.❔
✔️ tied performance values cause ranking to skip in method="rank;
and it also affects the total ranking number where some values
were ranked together
"""

print(f"\nClassify every supplier into the appropriate performance tier.")


def delivery_class(metric):

    if metric >= 95:
        return "platinum"

    elif metric >= 90:
        return "gold"

    elif metric >= 80:
        return "silver"

    else:
        return "high risk"


classification = sup_performance.apply(delivery_class)
print(classification)

print(f"\nfrequency and percentage distribution of performance tiers.")
perf_frequency = classification.value_counts()
perf_pct_distribution = classification.value_counts(normalize=True)
print("performance frequency")
print(perf_frequency)
print(perf_pct_distribution)

print(f"\nIdentify the number of suppliers requiring high-risk intervention.")
print(classification.loc[classification == "high risk"])
