import pandas as pd

# Drill 06: Fleet fuel consumption monitoring
print("\n💻 Drill 2: Fleet fuel consumption monitoring\n")
"""
🎯 Business scenario

The fleet management department is monitoring fuel consumption across
its delivery vehicles. Vehicles exceeding acceptable consumption thresholds
require investigation.
"""
fuel_consumption = {
    "TRK001": 28.5,
    "TRK002": 34.2,
    "TRK003": 41.8,
    "TRK004": 19.7,
    "TRK005": 37.4,
    "TRK006": 45.1,
    "TRK007": 30.0,
    "TRK008": 26.3,
    "TRK009": 39.8,
    "TRK010": 50.2,
}

print("1. Identify all vehicles exceeding 35 litres")
fuel_use = pd.Series(fuel_consumption)
carsover35_mask = fuel_use > 35
carsover35 = fuel_use.loc[carsover35_mask]
# alternatively:
carsover35 = fuel_use.loc[(fuel_use > 35)]
print(carsover35_mask)
print(carsover35)

normal_range = fuel_use.loc[(fuel_use >= 25) & (fuel_use <= 35)]
normal_range = fuel_use.loc[fuel_use.between(25, 35)]
print(f"\nIdentify all vehicles within the normal range")
print(normal_range)

print(f"\nIdentify efficient and critical vehicles in a single filtering operation.")

efficient_critical_range = fuel_use.loc[(fuel_use < 25) | (fuel_use > 40)]
print(efficient_critical_range)

print(f"\nExclude vehicles TRK003 and TRK006 from an investigation report")
fuel_usage = fuel_use.copy()
excluded_range = fuel_usage.drop(["TRK003", "TRK006"])
print(excluded_range)

print(f"\nCalculate the number and percentage of critical vehicles.")


def fuel_class(column):

    if column > 40:
        return "Critical"

    elif column > 35:
        return "Warning"

    elif column >= 25:
        return "Normal"

    else:
        return "Efficient"


classification = fuel_use.apply(fuel_class)
class_number = classification.value_counts()
class_pct = classification.value_counts(normalize=True)
print(classification)
print(class_number)
print(class_pct)

fueluse = fuel_use.copy()
fueluse.loc["TRK004"] = 22.5
print(f"\ncopied series")
print(fueluse)
print(f"\noriginal series")
print(fuel_use)
