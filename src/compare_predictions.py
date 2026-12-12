
from ultralytics import YOLO
from pathlib import Path
import json

MODEL_PATH = (
    "runs/segment/outputs/damage_training/"
    "yolo11n_seg_damage/weights/best.pt"
)

DATASET = Path(
    "datasets/damage_detection/yolo_dataset"
)

SOURCE = Path(
    "datasets/damage_detection/via_json"
)

model = YOLO(MODEL_PATH)

print("\nPREDICTION VS ACTUAL ANNOTATION")
print("=" * 60)

for split in ["val"]:

    image_folder = DATASET / "images" / split
    json_file = SOURCE / split / "via_project.json"

    with open(json_file, "r", encoding="utf-8") as file:
        annotations = json.load(file)

    results = model.predict(
        source=str(image_folder),
        imgsz=416,
        conf=0.25,
        device="cpu",
        verbose=False
    )

    actual_counts = {}
    predicted_counts = {}

    for item in annotations.values():

        filename = item.get("filename")

        if not filename:
            continue

        regions = item.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        for region in regions:
            category = str(
                region.get("region_attributes", {}).get(
                    "damage", ""
                )
            ).lower()

            actual_counts[category] = (
                actual_counts.get(category, 0) + 1
            )

    for result in results:

        if result.boxes is None:
            continue

        for box in result.boxes:
            class_id = int(box.cls[0])
            category = model.names[class_id]

            predicted_counts[category] = (
                predicted_counts.get(category, 0) + 1
            )

    print("\nACTUAL DAMAGE REGIONS")

    for category, count in sorted(actual_counts.items()):
        print(category, ":", count)

    print("\nPREDICTED DAMAGE DETECTIONS")

    for category, count in sorted(predicted_counts.items()):
        print(category, ":", count)

    print("\nCATEGORY COMPARISON")
    print("-" * 40)

    for category in model.names.values():

        actual = actual_counts.get(category, 0)
        predicted = predicted_counts.get(category, 0)

        print(
            f"{category:15} "
            f"Actual: {actual:3} "
            f"Predicted: {predicted:3}"
        )

print("\nCOMPARISON COMPLETED")
