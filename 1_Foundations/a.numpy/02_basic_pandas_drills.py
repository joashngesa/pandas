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
print(f"Number of columns: {supplier_df.shape[1]}\n")
print("table columns")
print(supplier_df.columns)
print("\nrow index")
print(supplier_df.index)

sup_id = supplier_df["supplier_id"]
print(f"\nNumber of supplier records: {sup_id.shape[0]}")
print(f"number of columns {supplier_df.shape[1]}")
print(f"\n{supplier_df}")

print("1 row represents one supplier in the dataset\n")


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
fleet_df = pd.DataFrame(fleet)
distance_km = fleet_df["distance_km"]
distance_km_df = fleet_df[["distance_km"]]

print("\n💻 Pandas Drills 2\n")
print(f"distance_km data structure type: {type(distance_km)}")
print(f"distance_km_df data structure type: {type(distance_km_df)}")
print(f"\ndistnace_km shape: {distance_km.shape}")
print(f"distnace_km_f shape: {distance_km_df.shape}\n")
print(f"distnace_km dimension: {distance_km.ndim}")
print(f"distnace_km_f dimension: {distance_km_df.ndim}\n")


distancekm_fuellitres = fleet_df[["distance_km", "fuel_litres"]]
print(
    f"type of the distance_km & fuel_litres dataframe column: {type(distancekm_fuellitres)}"
)
print(
    f"dimension of the distance_km & fuel_litres dataframe column: {distancekm_fuellitres.ndim}"
)
print(
    f"shape of the distance_km & fuel_litres dataframe column: {distancekm_fuellitres.shape}\n"
)
print("distancekm_fuellitres")
print(distancekm_fuellitres)
print("\nfleet table")
print(fleet_df)
