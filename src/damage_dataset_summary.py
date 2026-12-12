
from pathlib import Path
import json
from collections import Counter

BASE_DIR = Path("datasets/damage_detection/via_json")

for split in ["train", "val"]:

    json_path = BASE_DIR / split / "via_project.json"

    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    category_counts = Counter()
    annotated_images = 0
    total_regions = 0

    for item in data.values():

        regions = item.get("regions", [])

        if isinstance(regions, dict):
            regions = list(regions.values())

        if regions:
            annotated_images += 1

        for region in regions:

            category = region.get(
                "region_attributes", {}
            ).get("damage", "unknown")

            category_counts[str(category).lower()] += 1
            total_regions += 1

    print("\n" + "=" * 45)
    print(f"{split.upper()} DATASET SUMMARY")
    print("=" * 45)

    print("Annotated images:", annotated_images)
    print("Total damage regions:", total_regions)

    print("\nDamage category distribution:")

    for category, count in sorted(category_counts.items()):
        print(f"{category:15}: {count}")

print("\nDATASET SUMMARY COMPLETED")
