
from pathlib import Path
from collections import Counter

# Location of training labels
LABEL_DIR = Path(
    "datasets/damage_detection/"
    "yolo_detection_dataset/labels/train"
)

# Class ID to damage category
CLASS_NAMES = {
    0: "Dent",
    1: "Dislocation",
    2: "Scratch",
    3: "Shatter"
}

counts = Counter()
total_images = 0
empty_labels = 0

# Read every annotation file
for label_file in LABEL_DIR.glob("*.txt"):
    total_images += 1

    lines = label_file.read_text().strip().splitlines()

    if not lines:
        empty_labels += 1
        continue

    for line in lines:
        values = line.split()
        class_id = int(values[0])
        counts[class_id] += 1

print("\nTRAINING DATASET CLASS DISTRIBUTION")
print("=" * 45)

for class_id, class_name in CLASS_NAMES.items():
    print(f"{class_name}: {counts[class_id]} annotations")

print("=" * 45)
print(f"Total annotations: {sum(counts.values())}")
print(f"Total label files: {total_images}")
print(f"Empty label files: {empty_labels}")
