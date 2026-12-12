
from pathlib import Path
from collections import defaultdict

LABEL_DIR = Path(
    "datasets/damage_detection/"
    "yolo_detection_dataset/labels/train"
)

CLASS_NAMES = {
    0: "Dent",
    1: "Dislocation",
    2: "Scratch",
    3: "Shatter"
}

image_counts = defaultdict(int)

for label_file in LABEL_DIR.glob("*.txt"):

    classes_in_image = set()

    for line in label_file.read_text().splitlines():

        if not line.strip():
            continue

        class_id = int(line.split()[0])
        classes_in_image.add(class_id)

    for class_id in classes_in_image:
        image_counts[class_id] += 1

print("\nIMAGES CONTAINING EACH DAMAGE CATEGORY")
print("=" * 45)

for class_id, name in CLASS_NAMES.items():
    print(f"{name}: {image_counts[class_id]} images")

print("=" * 45)
