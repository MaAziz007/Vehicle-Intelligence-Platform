
import sys
import json
from pathlib import Path

# Add the main project folder to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

# Import the three completed components
from src.vehicle_classification.vehicle_type import detect_vehicle
from src.customer_intent.intent_extractor import extract_customer_intent
from src.metadata.metadata_extractor import get_vehicle_metadata


def create_service_record(image_path, customer_message, vehicle_name):

    # 1. Detect vehicle from CCTV image
    vehicle_detections = detect_vehicle(image_path)

    if vehicle_detections:
        vehicle_detection = max(
            vehicle_detections,
            key=lambda x: x["confidence"]
        )
    else:
        vehicle_detection = {
            "vehicle_type": "unknown",
            "confidence": 0
        }

    # 2. Extract customer intent and reported damage
    customer_details = extract_customer_intent(customer_message)

    # 3. Retrieve vehicle specifications
    metadata_result = get_vehicle_metadata(vehicle_name)

    # 4. Combine all information
    service_record = {
        "vehicle_detection": vehicle_detection,
        "customer_details": customer_details,
        "vehicle_metadata": metadata_result,
        "service_priority": customer_details["service_priority"]
    }

    return service_record


if __name__ == "__main__":

    print("=== VEHICLE INTELLIGENCE PLATFORM ===")

    image_path = input("\nEnter vehicle image path: ")
    customer_message = input("Enter customer message: ")
    vehicle_name = input("Enter vehicle name: ")

    try:
        result = create_service_record(
            image_path,
            customer_message,
            vehicle_name
        )

        print("\n=== FINAL VEHICLE SERVICE RECORD ===")
        print(json.dumps(result, indent=4, default=str))

        # Save the output as a JSON file
        output_folder = PROJECT_ROOT / "outputs"
        output_folder.mkdir(exist_ok=True)

        output_file = output_folder / "service_record.json"

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, default=str)

        print(f"\nService record saved to: {output_file}")

    except Exception as error:
        print("\nError creating service record:", error)
