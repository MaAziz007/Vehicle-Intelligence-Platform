
from pathlib import Path

ROOT = Path("datasets/vehicle_classification/images_cv")

train_folder = next(
    folder for folder in ROOT.rglob("train")
    if folder.is_dir()
    and (folder.parent / "val").is_dir()
    and (folder.parent / "test").is_dir()
)

DATA_PATH = train_folder.parent

print("TRAIN FOLDER STRUCTURE")
print("=" * 50)

def show_structure(folder, level=0, max_depth=3):
    if level > max_depth:
        return

    for item in sorted(folder.iterdir()):
        if item.is_dir():
            print("  " * level + "[FOLDER] " + item.name)
            show_structure(item, level + 1, max_depth)

show_structure(DATA_PATH / "train", max_depth=2)
