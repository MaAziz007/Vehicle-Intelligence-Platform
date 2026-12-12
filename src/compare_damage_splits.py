
from pathlib import Path
import hashlib

ROOT = Path("datasets/damage_detection/via_json")

train_folder = ROOT / "train"
val_folder = ROOT / "val"

extensions = {".jpg", ".jpeg", ".png"}

def get_hash(path):
    hasher = hashlib.md5()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            hasher.update(chunk)

    return hasher.hexdigest()


train_images = {
    p.name: p for p in train_folder.iterdir()
    if p.is_file() and p.suffix.lower() in extensions
}

val_images = {
    p.name: p for p in val_folder.iterdir()
    if p.is_file() and p.suffix.lower() in extensions
}

same_names = set(train_images) & set(val_images)

identical_images = []
different_images = []

for filename in sorted(same_names):
    train_hash = get_hash(train_images[filename])
    val_hash = get_hash(val_images[filename])

    if train_hash == val_hash:
        identical_images.append(filename)
    else:
        different_images.append(filename)

print("\nTRAIN AND VALIDATION COMPARISON")
print("=" * 50)

print("Training image files:", len(train_images))
print("Validation image files:", len(val_images))
print("Common filenames:", len(same_names))
print("Identical image files:", len(identical_images))
print("Different image files:", len(different_images))

print("\nCOMPARISON COMPLETED")
