
from pathlib import Path
import json
import shutil
from PIL import Image

# Original dataset
SOURCE = Path("datasets/damage_detection/via_json")

# New dataset (original files remain untouched)
OUTPUT = Path("datasets/damage_detection/yolo_dataset")

# Damage categories and their YOLO class IDs
CLASSES = [
    "dent",
    "dislocation",
    "scratch",
    "shatter"
]

CLASS_IDS = {
    name: index for index, name in enumerate(CLASSES)
}


def convert_split(split):

    source_folder = SOURCE / split
    json_file = source_folder / "via_project.json"

    images_output = OUTPUT / "images" / split
    labels_output = OUTPUT / "labels" / split

    images_output.mkdir(parents=True, exist_ok=True)
    labels_output.mkdir(parents=True, exist_ok=True)

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    converted = 0
    skipped = 0

    for item in data.values():

        filename = item.get("filename")

        if not filename:
            skipped += 1
            continue

        image_path = source_folder / filename

        if not image_path.exists():
            print("Missing image:", image_path)
            skipped += 1
            continue

        with Image.open(image_path) as image:
            width, height = image.size

        regions = item.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        yolo_lines = []

        for region in regions:

            shape = region.get("shape_attributes", {})
            attributes = region.get("region_attributes", {})

            xs = shape.get("all_points_x", [])
            ys = shape.get("all_points_y", [])

            if len(xs) != len(ys) or len(xs) < 3:
                continue

            # Read the damage category
            damage = str(attributes.get("damage", "")).strip().lower()

            if damage not in CLASS_IDS:
                continue

            # Clip coordinates to image boundaries
            points = []

            for x, y in zip(xs, ys):

                x = max(0, min(float(x), width - 1))
                y = max(0, min(float(y), height - 1))

                # Normalize coordinates between 0 and 1
                points.append(x / width)
                points.append(y / height)

            class_id = CLASS_IDS[damage]

            line = str(class_id) + " " + " ".join(
                f"{point:.6f}" for point in points
            )

            yolo_lines.append(line)

        if not yolo_lines:
            skipped += 1
            continue

        # Copy image to the new dataset
        output_image = images_output / filename
        shutil.copy2(image_path, output_image)

        # Save YOLO segmentation label
        label_filename = Path(filename).stem + ".txt"
        output_label = labels_output / label_filename

        output_label.write_text(
            "\n".join(yolo_lines),
            encoding="utf-8"
        )

        converted += 1

    print(f"\n{split.upper()} SPLIT")
    print("Images converted:", converted)
    print("Images skipped:", skipped)


def create_yaml():

    yaml_content = f"""path: {OUTPUT.resolve().as_posix()}
train: images/train
val: images/val

names:
"""

    for index, name in enumerate(CLASSES):
        yaml_content += f"  {index}: {name}\n"

    yaml_path = OUTPUT / "data.yaml"

    yaml_path.write_text(yaml_content, encoding="utf-8")

    print("\nYOLO configuration created:", yaml_path)


if __name__ == "__main__":

    print("\nDAMAGE DATASET CONVERSION")
    print("=" * 50)

    convert_split("train")
    convert_split("val")

    create_yaml()

    print("\nCONVERSION COMPLETED")
