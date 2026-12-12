
from pathlib import Path
from PIL import Image

BASE = Path("datasets/damage_detection/yolo_detection_dataset")

total_images = 0
total_boxes = 0
errors = 0

for split in ["train", "val"]:

    image_dir = BASE / "images" / split
    label_dir = BASE / "labels" / split

    images = list(image_dir.glob("*"))

    print(f"\n{split.upper()} DATASET")
    print("=" * 40)

    for image_path in images:

        if image_path.suffix.lower() not in [
            ".jpg", ".jpeg", ".png"
        ]:
            continue

        label_path = label_dir / (
            image_path.stem + ".txt"
        )

        total_images += 1

        if not label_path.exists():
            print("Missing label:", image_path.name)
            errors += 1
            continue

        with Image.open(image_path) as image:
            width, height = image.size

        lines = label_path.read_text(
            encoding="utf-8"
        ).strip().splitlines()

        for line in lines:

            if not line.strip():
                continue

            values = line.split()

            if len(values) != 5:
                print("Incorrect format:", image_path.name)
                errors += 1
                continue

            class_id = int(values[0])
            x, y, w, h = map(float, values[1:])

            if class_id not in [0, 1, 2, 3]:
                print("Invalid class:", image_path.name)
                errors += 1
                continue

            if not all(0 <= v <= 1 for v in [x, y, w, h]):
                print("Invalid coordinates:", image_path.name)
                errors += 1
                continue

            if w <= 0 or h <= 0:
                print("Invalid box size:", image_path.name)
                errors += 1
                continue

            total_boxes += 1

    print("Images checked:", len(images))

print("\nFINAL VALIDATION")
print("=" * 40)
print("Total images:", total_images)
print("Total bounding boxes:", total_boxes)
print("Errors:", errors)

if errors == 0:
    print("\nALL CHECKS PASSED!")
else:
    print("\nPLEASE INVESTIGATE THE ERRORS.")
