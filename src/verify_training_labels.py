
import zipfile
import os
import json
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

RAW_FOLDER = "datasets/raw"


def inspect_vehicle_classes():

    filename = "wwat1xao1na7r2m6uxpw4j.zip"
    path = os.path.join(RAW_FOLDER, filename)

    print("\n========== VEHICLE CLASSIFICATION ==========")

    classes = defaultdict(Counter)
    image_count = 0

    with zipfile.ZipFile(path, "r") as archive:

        for name in archive.namelist():

            if not name.lower().endswith(
                (".jpg", ".jpeg", ".png")
            ):
                continue

            parts = name.split("/")

            if len(parts) >= 5 and parts[2] in [
                "train", "val", "test"
            ]:

                split = parts[2]
                class_name = parts[3]

                classes[split][class_name] += 1
                image_count += 1

        print("Images found:", image_count)

        for split, counts in classes.items():

            print("\nSPLIT:", split)
            print("Number of classes:", len(counts))

            for label, count in counts.most_common():
                print(label, ":", count)


def inspect_damage_xml():

    print("\n========== XML DAMAGE LABELS ==========")

    filenames = [
        "archive (1).zip",
        "archive (2).zip"
    ]

    for filename in filenames:

        path = os.path.join(RAW_FOLDER, filename)
        labels = Counter()

        with zipfile.ZipFile(path, "r") as archive:

            for name in archive.namelist():

                if name.lower().endswith(".xml"):

                    try:
                        root = ET.fromstring(
                            archive.read(name)
                        )

                        for obj in root.findall(".//object"):

                            label = obj.find("name")

                            if label is not None:
                                labels[label.text] += 1

                    except ET.ParseError:
                        continue

        print("\nDATASET:", filename)

        for label, count in labels.items():
            print(label, ":", count)


def inspect_via_damage():

    print("\n========== VIA DAMAGE LABELS ==========")

    path = os.path.join(RAW_FOLDER, "archive.zip")

    labels = Counter()

    with zipfile.ZipFile(path, "r") as archive:

        for name in archive.namelist():

            if name.endswith(".json"):

                data = json.loads(archive.read(name))

                for record in data.values():

                    for region in record.get("regions", []):

                        attributes = region.get(
                            "region_attributes", {}
                        )

                        damage = attributes.get("damage")

                        if damage:
                            labels[damage] += 1

    for label, count in labels.items():
        print(label, ":", count)


if __name__ == "__main__":

    inspect_vehicle_classes()
    inspect_damage_xml()
    inspect_via_damage()

    print("\nLABEL VERIFICATION COMPLETED")
