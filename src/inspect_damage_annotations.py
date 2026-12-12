
from pathlib import Path
import xml.etree.ElementTree as ET
import json
from collections import Counter

ROOT = Path("datasets/damage_detection")

print("\nDAMAGE ANNOTATION INSPECTION")
print("=" * 60)

# Inspect XML annotation datasets
for folder_name in ["xml_stage1", "xml_stage2"]:
    folder = ROOT / folder_name
    xml_files = list(folder.rglob("*.xml"))

    labels = Counter()

    print(f"\n{folder_name.upper()}")
    print("-" * 50)
    print("XML files found:", len(xml_files))

    for xml_file in xml_files:
        try:
            tree = ET.parse(xml_file)
            for obj in tree.findall(".//object"):
                name = obj.findtext("name")
                if name:
                    labels[name.strip()] += 1
        except ET.ParseError:
            print("Could not read:", xml_file.name)

    print("Annotation labels:")
    for label, count in labels.most_common():
        print(f"{label}: {count}")

# Inspect VIA JSON annotations
via_folder = ROOT / "via_json"
json_files = list(via_folder.rglob("*.json"))

print("\nVIA JSON DATASET")
print("-" * 50)
print("JSON files found:", len(json_files))

for json_file in json_files:
    try:
        with open(json_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        labels = Counter()

        # VIA annotation files commonly store regions per image
        entries = data.values() if isinstance(data, dict) else data

        for entry in entries:
            if not isinstance(entry, dict):
                continue

            regions = entry.get("regions", [])

            if isinstance(regions, dict):
                regions = regions.values()

            for region in regions:
                attributes = region.get("region_attributes", {})
                for label, value in attributes.items():
                    if value:
                        labels[label] += 1

        print("\nFile:", json_file.name)
        print("Damage labels:", dict(labels))

    except Exception as error:
        print("Could not inspect", json_file.name, ":", error)

print("\nINSPECTION COMPLETED")
