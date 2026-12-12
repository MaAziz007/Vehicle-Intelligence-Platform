
from pathlib import Path
import json

ROOT = Path("datasets/vehicle_classification/images_cv")

print("\nVEHICLE CLASSIFICATION DATASET INSPECTION")
print("=" * 55)

# Locate train, validation and test folders automatically
for split in ["train", "val", "test"]:
    folders = list(ROOT.rglob(split))
    split_path = next(
        (folder for folder in folders if folder.is_dir()),
        None
    )

    print(f"\n{split.upper()} DATASET")
    print("-" * 40)

    if split_path is None:
        print("Folder not found.")
        continue

    classes = sorted(
        folder for folder in split_path.iterdir()
        if folder.is_dir()
    )

    total_images = 0

    for class_folder in classes:
        image_count = sum(
            1 for file in class_folder.rglob("*")
            if file.is_file()
            and file.suffix.lower() in [".jpg", ".jpeg", ".png"]
        )
        total_images += image_count
        print(f"{class_folder.name}: {image_count} images")

    print("Number of classes:", len(classes))
    print("Total images:", total_images)

# Locate metadata automatically
metadata_files = list(ROOT.rglob("meta.json"))

print("\nDATASET METADATA")
if metadata_files:
    with open(metadata_files[0], "r", encoding="utf-8") as file:
        metadata = json.load(file)
    print(json.dumps(metadata, indent=2)[:3000])
else:
    print("meta.json not found.")
