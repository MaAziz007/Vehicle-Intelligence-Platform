
from pathlib import Path
from PIL import Image
import json
import shutil

BASE = Path("datasets/damage_detection/via_json")

OUTPUT = Path(
    "datasets/damage_detection/yolo_detection_dataset"
)

CLASSES = {
    "dent": 0,
    "dislocation": 1,
    "scratch": 2,
    "shatter": 3
}

for split in ["train", "val"]:

    source_dir = BASE / split

    image_output = OUTPUT / "images" / split
    label_output = OUTPUT / "labels" / split

    image_output.mkdir(parents=True, exist_ok=True)
    label_output.mkdir(parents=True, exist_ok=True)

    json_path = source_dir / "via_project.json"

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    image_count = 0
    box_count = 0

    for item in data.values():

        filename = item.get("filename")
        image_path = source_dir / filename

        if not image_path.exists():
            continue

        with Image.open(image_path) as image:
            width, height = image.size

        shutil.copy2(
            image_path,
            image_output / filename
        )

        regions = item.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        labels = []

        for region in regions:

            shape = region.get("shape_attributes", {})

            xs = shape.get("all_points_x", [])
            ys = shape.get("all_points_y", [])

            if len(xs) < 3 or len(xs) != len(ys):
                continue

            attributes = region.get(
                "region_attributes", {}
            )

            category = str(
                attributes.get("damage", "")
            ).lower().strip()

            if category not in CLASSES:
                continue

            # Calculate bounding box from polygon.
            x_min = max(0, min(xs))
            x_max = min(width - 1, max(xs))

            y_min = max(0, min(ys))
            y_max = min(height - 1, max(ys))

            if x_max <= x_min or y_max <= y_min:
                continue

            # Convert to YOLO normalized format.
            x_center = ((x_min + x_max) / 2) / width
            y_center = ((y_min + y_max) / 2) / height

            box_width = (x_max - x_min) / width
            box_height = (y_max - y_min) / height

            class_id = CLASSES[category]

            labels.append(
                f"{class_id} "
                f"{x_center:.6f} "
                f"{y_center:.6f} "
                f"{box_width:.6f} "
                f"{box_height:.6f}"
            )

        label_path = (
            label_output / f"{Path(filename).stem}.txt"
        )

        label_path.write_text(
            "\n".join(labels),
            encoding="utf-8"
        )

        image_count += 1
        box_count += len(labels)

    print("\n", split.upper())
    print("Images copied:", image_count)
    print("Bounding boxes created:", box_count)

# Create YOLO configuration.
yaml_content = """path: datasets/damage_detection/yolo_detection_dataset
train: images/train
val: images/val

names:
  0: dent
  1: dislocation
  2: scratch
  3: shatter
"""

yaml_path = OUTPUT / "data.yaml"

yaml_path.write_text(
    yaml_content,
    encoding="utf-8"
)

print("\nDETECTION DATASET CONVERSION COMPLETED")
print("Dataset location:", OUTPUT)
print("Configuration:", yaml_path)
