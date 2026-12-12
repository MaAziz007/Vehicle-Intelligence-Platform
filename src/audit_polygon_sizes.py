
from pathlib import Path
from PIL import Image
import json
import numpy as np

BASE = Path("datasets/damage_detection/via_json")

for split in ["train", "val"]:

    json_path = BASE / split / "via_project.json"

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("\n" + "=" * 55)
    print(split.upper(), "POLYGON SIZE AUDIT")
    print("=" * 55)

    for item in data.values():

        filename = item.get("filename")
        image_path = BASE / split / filename

        if not image_path.exists():
            continue

        with Image.open(image_path) as image:
            width, height = image.size

        regions = item.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        for region in regions:

            shape = region.get("shape_attributes", {})

            xs = shape.get("all_points_x", [])
            ys = shape.get("all_points_y", [])

            if len(xs) < 3 or len(ys) < 3:
                continue

            polygon_area = abs(
                sum(
                    xs[i] * ys[(i + 1) % len(xs)]
                    - xs[(i + 1) % len(xs)] * ys[i]
                    for i in range(len(xs))
                )
            ) / 2

            image_area = width * height
            percentage = (polygon_area / image_area) * 100

            category = region.get(
                "region_attributes", {}
            ).get("damage", "unknown")

            print(
                f"{filename:15} "
                f"{str(category):12} "
                f"Area covered: {percentage:.2f}%"
            )

print("\nPOLYGON AUDIT COMPLETED")
