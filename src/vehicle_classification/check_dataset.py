
from pathlib import Path

DATASET = Path(
    "datasets/vehicle_classification/images_cv/"
    "images.cv_wwat1xao1na7r2m6uxpw4j/data"
)

for split in ["train", "test"]:
    split_path = DATASET / split

    print(f"\n{split.upper()} DATASET")
    print("-" * 40)

    for category in sorted(split_path.iterdir()):
        if category.is_dir():
            image_count = sum(
                1 for file in category.rglob("*")
                if file.suffix.lower() in [".jpg", ".jpeg", ".png"]
            )

            print(f"{category.name}: {image_count} images")
