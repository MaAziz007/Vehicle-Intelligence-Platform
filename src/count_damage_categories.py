
from pathlib import Path
import json
from collections import Counter

ROOT = Path("datasets/damage_detection/via_json")

category_counts = Counter()
image_counts = Counter()
total_images = 0
total_regions = 0

json_files = list(ROOT.rglob("*.json"))

print("\nDAMAGE CATEGORY ANALYSIS")
print("=" * 50)

for json_file in json_files:

    print(f"\nFile: {json_file.name}")
    
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    file_counts = Counter()

    for image_data in data.values():

        regions = image_data.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        if not regions:
            continue

        total_images += 1

        for region in regions:

            attributes = region.get("region_attributes", {})

            for label in attributes.values():

                if label:
                    label = str(label).strip().lower()
                    category_counts[label] += 1
                    file_counts[label] += 1
                    total_regions += 1

    print("Categories in this file:")
    for category, count in sorted(file_counts.items()):
        print(f"{category}: {count}")

print("\n" + "=" * 50)
print("FINAL TOTALS")

for category, count in sorted(category_counts.items()):
    print(f"{category}: {count}")

print("\nTotal annotated images:", total_images)
print("Total annotated damage regions:", total_regions)

print("\nANALYSIS COMPLETED")
