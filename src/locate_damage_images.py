
from pathlib import Path
import json

ROOT = Path("datasets/damage_detection")
JSON_FOLDER = ROOT / "via_json"

image_extensions = {".jpg", ".jpeg", ".png"}

# Build an index of image filenames and their full paths
image_index = {}

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in image_extensions:
        image_index.setdefault(path.name.lower(), []).append(path)

print("\nDAMAGE IMAGE LOCATION INSPECTION")
print("=" * 65)

for json_file in sorted(JSON_FOLDER.rglob("*.json")):

    split_name = json_file.parent.name

    print(f"\nDATASET SPLIT: {split_name.upper()}")
    print("Annotation file:", json_file)

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    shown = 0

    for image_data in data.values():

        filename = image_data.get("filename")

        if not filename:
            continue

        regions = image_data.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        if not regions:
            continue

        matches = image_index.get(filename.lower(), [])

        print(f"\nImage: {filename}")
        print("Matching locations:")

        for match in matches:
            print("  ", match)

        shown += 1

        if shown >= 8:
            break

print("\nINSPECTION COMPLETED")
