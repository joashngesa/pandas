import pandas as pd

# Drill 01: Supplier dataset construction and inspection
"""
The procurement department has received a collection of supplier
performance records represented as Python dictionaries.

The department wants to establish the structural characteristics of
the dataset before further processing
"""

suppliers = [
    {
        "supplier_id": "S101",
        "region": "Western",
        "orders_delivered": 145,
        "orders_late": 12,
        "performance_score": 91.5,
    },
    {
        "supplier_id": "S102",
        "region": "Eastern",
        "orders_delivered": 210,
        "orders_late": 18,
        "performance_score": 88.2,
    },
    {
        "supplier_id": "S103",
        "region": "Northern",
        "orders_delivered": 95,
        "orders_late": 7,
        "performance_score": 93.1,
    },
    {
        "supplier_id": "S104",
        "region": "Western",
        "orders_delivered": 175,
        "orders_late": 23,
        "performance_score": 81.4,
    },
    {
        "supplier_id": "S105",
        "region": "Central",
        "orders_delivered": 320,
        "orders_late": 15,
        "performance_score": 96.8,
    },
]

supplier_df = pd.DataFrame(suppliers)

print("💻 Pandas Drills\n")
print(f"Original python data structure type: {type(suppliers)}\n")
print(f"Resulting pandas data structure type: {type(supplier_df)}\n")
print(f"Dataset shape: {supplier_df.shape}\n")
print(f"Number of dimensions: {supplier_df.ndim}\n")
print("table columns")
print(supplier_df.columns)
print("\nrow index")
print(supplier_df.index)

sup_id = supplier_df["supplier_id"]
print(f"\nNumber of supplier records: {sup_id.shape}")
print(f"Columns (second figure in the bracket): {supplier_df.shape}")
print(f"\n{supplier_df}")

print("1 row represents one supplier in the dataset")


# Drill 2: Understanding series and data frames
"""
Business scenario
The transportation department is examining the structural behaviour
of individual columns within a fleet operations dataset
"""
fleet = {
    "vehicle_id": ["V001", "V002", "V003", "V004", "V005"],
    "vehicle_type": ["Truck", "Van", "Truck", "Trailer", "Van"],
    "distance_km": [1200, 850, 2100, 1700, 650],
    "fuel_litres": [360, 110, 580, 480, 90],
    "maintenance_cost": [450, 180, 720, 560, 120],
}
