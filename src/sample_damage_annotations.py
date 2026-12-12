
from pathlib import Path
import xml.etree.ElementTree as ET
import json

ROOT = Path("datasets/damage_detection")

print("\nXML ANNOTATION EXAMPLES")
print("=" * 55)

for folder_name in ["xml_stage1", "xml_stage2"]:
    xml_files = list((ROOT / folder_name).rglob("*.xml"))

    print(f"\n{folder_name.upper()}")

    if not xml_files:
        print("No XML files found.")
        continue

    for xml_file in xml_files[:2]:
        print("\nFile:", xml_file.name)

        try:
            tree = ET.parse(xml_file)
            print(ET.tostring(
                tree.getroot(),
                encoding="unicode"
            )[:1800])
        except Exception as error:
            print("Error:", error)

print("\nVIA JSON ANNOTATION EXAMPLES")
print("=" * 55)

json_files = list((ROOT / "via_json").rglob("*.json"))

for json_file in json_files[:2]:
    print("\nFile:", json_file.name)

    try:
        with open(json_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        print(json.dumps(data, indent=2)[:3000])
    except Exception as error:
        print("Error:", error)
