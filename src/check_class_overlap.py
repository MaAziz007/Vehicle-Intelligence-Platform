
from pathlib import Path

ROOT = Path("datasets/vehicle_classification/images_cv")

train_folder = next(
    folder for folder in ROOT.rglob("train")
    if folder.is_dir()
    and (folder.parent / "val").is_dir()
    and (folder.parent / "test").is_dir()
)

DATA_PATH = train_folder.parent

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

def get_image_counts(split):
    folder = DATA_PATH / split
    counts = {}

    for class_folder in folder.iterdir():
        if class_folder.is_dir():
            count = sum(
                1 for file in class_folder.rglob("*")
                if file.is_file()
                and file.suffix.lower() in IMAGE_EXTENSIONS
            )
            counts[class_folder.name] = count

    return counts

train = get_image_counts("train")
val = get_image_counts("val")
test = get_image_counts("test")

common = sorted(set(train) & set(val) & set(test))

print("\nCOMMON CATEGORY IMAGE REPORT")
print("=" * 75)

print(f"{'CATEGORY':<55} {'TRAIN':>7} {'VAL':>7} {'TEST':>7}")

for category in common:
    print(
        f"{category[:54]:<55}"
        f"{train[category]:>7}"
        f"{val[category]:>7}"
        f"{test[category]:>7}"
    )

print("\nTotal common categories:", len(common))
print("Images in common categories:")
print("Train:", sum(train[c] for c in common))
print("Validation:", sum(val[c] for c in common))
print("Test:", sum(test[c] for c in common))
