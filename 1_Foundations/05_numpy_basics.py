import numpy as np

print("\n💻 Drill 7: FLEET FUEL CONSUMPTION QUALITY CONTROL\n")
"""
🎯 Primary focus: Boolean masking, conditional transformation and
record reconciliation.
"""
fuel_consumption = [
    120.5,
    -15.0,
    240.0,
    0.0,
    385.5,
    620.0,
    95.0,
    150.0,
    480.0,
    -8.5,
    310.0,
    500.0,
    520.0,
    75.0,
    199.5,
    410.0,
]
"""
👩🏾‍⚖️ Business rules
A valid fuel consumption observation must be greater than zero and
less than or equal to 500 litres.
"""
fuel_use = np.array(fuel_consumption)
valid_mask = (fuel_use > 0) & (fuel_use <= 500)
valid = fuel_use[valid_mask]
invalid = fuel_use[~valid_mask]

print("\nvalid")
print(valid)
print("\ninvalid")
print(invalid)

tot_consumption = valid.sum()
avg_consumption = valid.mean()
print("\ntotal consumption")
print(tot_consumption)
print("\navg consumption")
print(avg_consumption)


classification = np.where(
    valid >= 300, "HIGH", np.where((valid >= 100), "MODERATE", "LOW")
)
print(classification)

# calculate record counts
input_count = fuel_use.size
valid_count = valid.size
invalid_count = invalid.size
classes_count = classification.size

if input_count == valid_count + invalid_count:
    print("\n✅input reconciliation with valid & invalid passed")

else:
    print("❌ nput reconciliation with valid & invalid failed")

if valid_count == classes_count:
    print("\n✅input reconciliation with classes_count passed")

else:
    print(f"❌ input reconciliation with classes_count, {classes_count} failed")


# DRILLL 08: INVENTORY MEMORY ISOLATION
print("\n💻 Drill 7: FLEET FUEL CONSUMPTION QUALITY CONTROL\n")
"""
🎯 Primary focus: Copies, vies and memory awareness.
"""
inventory = [120, 85, 200, 45, 150, 95, 175, 65, 220, 310]
raw_inventory = np.array(inventory)
subset = raw_inventory[1:6]
subset[1] = 999

print("\ninventory")
print(raw_inventory)

raw_inventory_ini = np.array(inventory)
subset = raw_inventory_ini[1:6].copy()
subset[1] = 999

print("\ninventory reinitialized")
print(raw_inventory_ini)

print(np.shares_memory(raw_inventory, raw_inventory_ini))

"""
when source data must remain unchanged, it is important to use copy
in order not to alter the original data
"""

# data inspection
int_1 = raw_inventory_ini.astype(np.int16)
int_2 = raw_inventory_ini.astype(np.int32)
int_3 = raw_inventory_ini.astype(np.int64)

print(f"int16 memory consumption is {int_1.nbytes} and the size is {int_1.itemsize}")
print(f"int32 memory consumption is {int_2.nbytes} and the size is {int_2.itemsize}")
print(f"int64 memory consumption is {int_3.nbytes} and the size is {int_3.itemsize}")
