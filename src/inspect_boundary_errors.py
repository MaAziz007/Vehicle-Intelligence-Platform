
from pathlib import Path
from PIL import Image
import json

ROOT = Path("datasets/damage_detection/via_json/train")
JSON_FILE = ROOT / "via_project.json"

target_images = {"50.jpg", "83.jpg"}

with open(JSON_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

print("\nBOUNDARY ERROR INSPECTION")
print("=" * 60)

for item in data.values():

    filename = item.get("filename")

    if filename not in target_images:
        continue

    image_path = ROOT / filename

    with Image.open(image_path) as image:
        width, height = image.size

    print(f"\nImage: {filename}")
    print(f"Image dimensions: {width} x {height}")

    regions = item.get("regions", [])

    if isinstance(regions, dict):
        regions = list(regions.values())

    for index, region in enumerate(regions, start=1):

        shape = region.get("shape_attributes", {})
        xs = shape.get("all_points_x", [])
        ys = shape.get("all_points_y", [])

        if not xs or not ys:
            continue

        print(f"\nRegion {index}")
        print("Damage category:",
              region.get("region_attributes", {}))
        print("Minimum X:", min(xs))
        print("Maximum X:", max(xs))
        print("Minimum Y:", min(ys))
        print("Maximum Y:", max(ys))

        print("Outside boundary:",
              min(xs) < 0 or max(xs) >= width
              or min(ys) < 0 or max(ys) >= height)

print("\nINSPECTION COMPLETED")
