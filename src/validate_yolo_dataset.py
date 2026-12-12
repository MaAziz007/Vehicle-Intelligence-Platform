
from pathlib import Path

ROOT = Path("datasets/damage_detection/yolo_dataset")

splits = ["train", "val"]
valid_classes = {0, 1, 2, 3}

for split in splits:

    image_folder = ROOT / "images" / split
    label_folder = ROOT / "labels" / split

    images = list(image_folder.glob("*"))
    labels = list(label_folder.glob("*.txt"))

    missing_labels = []
    invalid_labels = []
    checked_labels = 0

    print(f"\n{split.upper()} DATASET VALIDATION")
    print("=" * 50)

    for image in images:

        label_file = label_folder / (image.stem + ".txt")

        if not label_file.exists():
            missing_labels.append(image.name)
            continue

        checked_labels += 1

        lines = label_file.read_text(
            encoding="utf-8"
        ).strip().splitlines()

        for line_number, line in enumerate(lines, start=1):

            values = line.split()

            try:
                class_id = int(values[0])
                coordinates = [float(x) for x in values[1:]]

                if class_id not in valid_classes:
                    raise ValueError("Invalid class ID")

                if len(coordinates) < 6 or len(coordinates) % 2 != 0:
                    raise ValueError("Invalid polygon coordinates")

                if any(x < 0 or x > 1 for x in coordinates):
                    raise ValueError("Coordinates outside 0-1 range")

            except Exception as error:
                invalid_labels.append(
                    f"{label_file.name}, line {line_number}: {error}"
                )

    print("Images found:", len(images))
    print("Label files found:", len(labels))
    print("Labels checked:", checked_labels)
    print("Missing labels:", len(missing_labels))
    print("Invalid annotations:", len(invalid_labels))

    if missing_labels:
        print("Missing label examples:", missing_labels[:10])

    if invalid_labels:
        print("Invalid label examples:", invalid_labels[:10])

print("\nVALIDATION COMPLETED")
