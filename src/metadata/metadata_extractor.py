
import pandas as pd
from pathlib import Path

# Load the CarDekho dataset
DATASET_PATH = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "vehicle_metadata"
    / "cardekho"
    / "Car details v3.csv"
)

df = pd.read_csv(DATASET_PATH)

# Clean vehicle names for searching
df["name"] = df["name"].astype(str).str.strip()


def get_vehicle_metadata(vehicle_name):
    search_name = vehicle_name.strip().lower()

    # Search for matching vehicle names
    matches = df[
        df["name"].str.lower().str.contains(
            search_name, na=False, regex=False
        )
    ]

    if matches.empty:
        return {
            "status": "not_found",
            "message": "No matching vehicle found in the dataset."
        }

    # Use the first matching record
    vehicle = matches.iloc[0]

    metadata = {
        "vehicle_name": vehicle["name"],
        "year": int(vehicle["year"]),
        "fuel_type": vehicle["fuel"],
        "transmission": vehicle["transmission"],
        "kilometers_driven": int(vehicle["km_driven"]),
        "mileage": vehicle["mileage"],
        "engine": vehicle["engine"],
        "max_power": vehicle["max_power"],
        "torque": vehicle["torque"],
        "seats": vehicle["seats"],
        "selling_price": int(vehicle["selling_price"])
    }

    return {
        "status": "success",
        "vehicle_metadata": metadata
    }


if __name__ == "__main__":
    search = input("Enter vehicle name (example: Swift Dzire): ")

    result = get_vehicle_metadata(search)

    print("\nVehicle Metadata Result:")
    for key, value in result.items():
        print(f"{key}: {value}")
