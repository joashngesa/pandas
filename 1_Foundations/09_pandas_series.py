import pandas as pd
import numpy as np

# Drill 04: Cold chain temperature validation
print("\n💻 Drill 4: Cold chain temperature validation\n")
"""
🎯 Business scenario

Temperature readings have been received from refrigerated shipment
monitoring devices. Some sensors have submitted malformed, missing or
physically implausible values.
"""
temperature_readings = {
    "SHP001": "3.5",
    "SHP002": "7.2",
    "SHP003": None,
    "SHP004": "invalid",
    "SHP005": "-2.5",
    "SHP006": "4.8",
    "SHP007": "95",
    "SHP008": "2.1",
    "SHP009": "",
    "SHP010": "5.0",
    "SHP011": "-80",
    "SHP012": "6.3",
    "SHP013": " 4.2 ",
    "SHP014": "N/A",
    "SHP015": "8.5",
}
temp_records = temperature_readings.copy()
temp_records = pd.Series(temp_records)
normalized_temp = temp_records.astype("string").str.strip()
converted_temp = pd.to_numeric(normalized_temp, errors="coerce")
print("converted temperature records")
print(converted_temp)

print("Separately identify originally missing readings and conversion failures.")
missing_records = temp_records.isna()
print("missing records:")
print(f"{temp_records.loc[missing_records]}\n")
conversion_failures = converted_temp.isna()
print("conversion failures")
print(f"{temp_records.loc[conversion_failures]}")

print(f"\nIdentify physically invalid sensor readings.")
valid_mask = converted_temp.notna()
invalid = converted_temp.loc[~valid_mask]
print(invalid)

print(f"\nProduce a Series containing valid sensor readings")
complete_valid_mask = temp_records.notna() & converted_temp.notna()
valid = converted_temp.loc[complete_valid_mask]
print(valid)

print(f"\nSeparate compliant readings from temperature excursions.")

is_missing = normalized_temp.isna() | (normalized_temp == "")
is_conversion_failure = (~is_missing) & converted_temp.isna()
is_invalid_sensor = converted_temp.notna() & (
    (converted_temp < -40) | (converted_temp > 50)
)
is_excursions = (
    (converted_temp.notna())
    & (~is_missing)
    & (~is_invalid_sensor)
    & ((converted_temp < 2) | (converted_temp > 8))
)
is_compliant = (
    (converted_temp.notna())
    & (~is_missing)
    & (~is_invalid_sensor)
    & ((converted_temp >= 2) | (converted_temp <= 8))
)
condition = [
    mask.fillna(False).to_numpy(dtype=bool)
    for mask in [
        is_missing,
        is_conversion_failure,
        is_invalid_sensor,
        is_excursions,
        is_compliant,
    ]
]
choices = [
    "missing reading",
    "conversion failure",
    "invalid sensor reading",
    "temperature excursions",
    "compliant",
]

classification = pd.Series(
    np.select(condition, choices, default="unclassified"),
    index=temp_records.index,
)

print(f"\nclassification table")
print(classification)

compliant = classification.loc[classification == "compliant"]
print(f"\ncompliant classification")
print(compliant)

avg_valid_temp = valid.mean()
print(f"\nvalid average")
print(avg_valid_temp)

min_valid_temp = valid.min()
print(f"\nvalid minimum")
print(min_valid_temp)

max_valid_temp = valid.max()
print(f"\nvalid maximum")
print(max_valid_temp)

class_counts = classification.value_counts()
print(f"\nProduce reconciliation counts for all five classifications")
print(class_counts)

tot_class_counts = classification.value_counts().sum()
print(tot_class_counts)
original_count = converted_temp.size
print(original_count)

if tot_class_counts == original_count:
    print("count reconciliation passed ✅")

else:
    print("countb  reconciliation failed 🚫")
