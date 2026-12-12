
from pathlib import Path
import json
from collections import Counter

ROOT = Path("datasets/damage_detection")
JSON_FOLDER = ROOT / "via_json"

# Find all image files inside the damage dataset
image_extensions = {".jpg", ".jpeg", ".png"}

available_images = {}

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix.lower() in image_extensions:
        available_images.setdefault(path.name.lower(), []).append(path)

json_files = list(JSON_FOLDER.rglob("*.json"))

total_entries = 0
found_entries = 0
missing_entries = []
duplicate_names = []

print("\nDAMAGE IMAGE VERIFICATION")
print("=" * 55)

for json_file in json_files:

    print(f"\nChecking: {json_file}")

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    for image_data in data.values():

        filename = image_data.get("filename")

        if not filename:
            continue

        regions = image_data.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        if not regions:
            continue

        total_entries += 1

        matches = available_images.get(filename.lower(), [])

        if matches:
            found_entries += 1
        else:
            missing_entries.append(filename)

        if len(matches) > 1:
            duplicate_names.append(filename)

print("\n" + "=" * 55)
print("VERIFICATION RESULTS")

print("Annotated image entries:", total_entries)
print("Entries with matching image filenames:", found_entries)
print("Entries with missing image filenames:", len(missing_entries))
print("Filenames with multiple matching files:", len(duplicate_names))

if missing_entries:
    print("\nFirst 20 missing filenames:")
    for filename in missing_entries[:20]:
        print(filename)

if duplicate_names:
    print("\nFirst 20 filenames with multiple matches:")
    for filename in duplicate_names[:20]:
        print(filename)

print("\nIMAGE VERIFICATION COMPLETED")
