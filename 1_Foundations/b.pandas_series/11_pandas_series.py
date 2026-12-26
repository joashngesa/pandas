import pandas as pd

# Drill 06: Shipment status normalization
print("\n💻 Drill 6: Shipment status normalization\n")
"""
🎯 Business scenario

Multiple regional shipment systems submit inconsistent status codes.
Headquarters requires standardized values before the data can be loaded
into the central warehouse.
"""
shipment_statuses = {
    "SHP001": " D ",
    "SHP002": "delivered",
    "SHP003": "P",
    "SHP004": " pending ",
    "SHP005": "C",
    "SHP006": "CANCELLED",
    "SHP007": "IT",
    "SHP008": "in transit",
    "SHP009": None,
    "SHP010": "unknown",
    "SHP011": "",
    "SHP012": " d ",
    "SHP013": "returned",
    "SHP014": "R",
    "SHP015": "xyz",
    "SHP016": " IN TRANSIT ",
}
shpmt_status = shipment_statuses.copy()
shpmt_status = pd.Series(shpmt_status)

print("normalize case")
normalized = shpmt_status.str.lower()
print(normalized)
cleaned = normalized.str.strip()

missing_status = cleaned.loc[cleaned == ""]
print("missing_status")
print(missing_status)

status_map = {
    "d": "delivered",
    "p": "pending",
    "c": "cancelled",
    "it": "in transit",
    "r": "returned",
}
changed_status = cleaned.replace(status_map)
print(f"\ncleaned status")
print(changed_status)

allowed_status = [
    "delivered",
    "pending",
    "cancelled",
    "in transit",
    "returned",
]
valid_mask = changed_status.notna() & changed_status.isin(allowed_status)
valid_status = changed_status.loc[valid_mask]
print(f"\nvalid status")
print(valid_status)

invalid_mask = ~valid_mask
invalid_status = shpmt_status.loc[invalid_mask]
print(f"\ninvalid status")
print(invalid_status)

frequency_distro = valid_status.value_counts(normalize=True)
print(f"\nstatus frequency distribution")
print(frequency_distro)

print(f"\npct check: {frequency_distro.sum()}")

"""
is it accurate to say that the percentage can be deduced from frequency
distribution?
"""

valid_count = valid_status.size
invalid_count = invalid_status.size
original_count = shpmt_status.size

assert original_count == valid_count + invalid_count

if valid_count + invalid_count == original_count:
    print("passed count validation check ✅")

else:
    print("failed count validation count 🚫")

# used replace so as to maintain the valid values that were in the table
