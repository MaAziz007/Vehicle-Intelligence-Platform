
from pathlib import Path

# Paths for the first validation image
image_path = Path(
    "datasets/damage_detection/yolo_detection_dataset/images/val/1.jpg"
)

label_path = Path(
    "datasets/damage_detection/yolo_detection_dataset/labels/val/1.txt"
)

print("=" * 50)
print("CHECKING IMAGE AND LABEL")
print("=" * 50)

print("Image exists:", image_path.exists())
print("Label exists:", label_path.exists())

if label_path.exists():
    print("\nYOLO LABEL CONTENT:")
    print("-" * 50)

    lines = label_path.read_text().strip().splitlines()

    for line_number, line in enumerate(lines, start=1):
        print(f"Object {line_number}: {line}")

    print("\nTotal annotated objects:", len(lines))
else:
    print("\nLabel file not found. Check the dataset folder paths.")
