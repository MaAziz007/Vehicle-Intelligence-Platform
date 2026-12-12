
from pathlib import Path
from PIL import Image
import json

ROOT = Path("datasets/damage_detection/via_json")

for split in ["train", "val"]:

    split_folder = ROOT / split
    json_file = split_folder / "via_project.json"

    print(f"\n{split.upper()} IMAGE VALIDATION")
    print("=" * 50)

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    checked = 0
    missing = []
    unreadable = []
    dimension_mismatch = []

    for item in data.values():

        filename = item.get("filename")
        if not filename:
            continue

        regions = item.get("regions", [])
        if isinstance(regions, dict):
            regions = list(regions.values())

        if not regions:
            continue

        image_path = split_folder / filename

        if not image_path.exists():
            missing.append(filename)
            continue

        try:
            with Image.open(image_path) as image:
                image_width, image_height = image.size

            checked += 1

            for region in regions:
                shape = region.get("shape_attributes", {})

                xs = shape.get("all_points_x", [])
                ys = shape.get("all_points_y", [])

                if not xs or not ys:
                    continue

                if (
                    max(xs) >= image_width
                    or max(ys) >= image_height
                    or min(xs) < 0
                    or min(ys) < 0
                ):
                    dimension_mismatch.append(filename)
                    break

        except Exception:
            unreadable.append(filename)

    print("Images successfully checked:", checked)
    print("Missing images:", len(missing))
    print("Unreadable images:", len(unreadable))
    print("Annotations outside image boundaries:", len(dimension_mismatch))

    if missing:
        print("Missing examples:", missing[:10])

    if unreadable:
        print("Unreadable examples:", unreadable[:10])

    if dimension_mismatch:
        print("Boundary mismatch examples:", dimension_mismatch[:10])

print("\nVALIDATION COMPLETED")
