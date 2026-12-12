
from pathlib import Path
from PIL import Image, ImageDraw
import json

BASE = Path("datasets/damage_detection/via_json")
OUTPUT = Path("outputs/selected_annotation_review")

OUTPUT.mkdir(parents=True, exist_ok=True)

TARGET_IMAGES = ["96.jpg", "98.jpg", "153.jpg"]

json_path = BASE / "train" / "via_project.json"

with open(json_path, "r", encoding="utf-8") as file:
    data = json.load(file)

for item in data.values():

    filename = item.get("filename")

    if filename not in TARGET_IMAGES:
        continue

    image_path = BASE / "train" / filename

    if not image_path.exists():
        print("Image not found:", filename)
        continue

    image = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(image)

    regions = item.get("regions", [])

    if isinstance(regions, dict):
        regions = list(regions.values())

    for region in regions:

        shape = region.get("shape_attributes", {})

        xs = shape.get("all_points_x", [])
        ys = shape.get("all_points_y", [])

        if len(xs) < 3 or len(xs) != len(ys):
            continue

        points = list(zip(xs, ys))

        category = region.get(
            "region_attributes", {}
        ).get("damage", "unknown")

        draw.polygon(
            points,
            outline="red",
            width=4
        )

        x, y = points[0]

        draw.text(
            (x, max(0, y - 18)),
            str(category),
            fill="yellow",
            stroke_width=2,
            stroke_fill="black"
        )

    output_path = OUTPUT / f"annotated_{filename}"
    image.save(output_path)

    print("Saved:", output_path)

print("\nSELECTED ANNOTATION REVIEW COMPLETED")
