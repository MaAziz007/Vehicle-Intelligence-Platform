
import cv2
from pathlib import Path

# Project folder
ROOT = Path(__file__).resolve().parent.parent

# Original validation image and its annotation
IMAGE_PATH = ROOT / "datasets/damage_detection/yolo_detection_dataset/images/val/7.jpg"
LABEL_PATH = ROOT / "datasets/damage_detection/yolo_detection_dataset/labels/val/7.txt"

# Output folder
OUTPUT_DIR = ROOT / "outputs/detection_label_review"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "validation_7.jpg"

# Damage class names
CLASS_NAMES = {
    0: "dent",
    1: "dislocation",
    2: "scratch",
    3: "shatter"
}

# Load image
image = cv2.imread(str(IMAGE_PATH))

if image is None:
    raise FileNotFoundError(f"Could not find image: {IMAGE_PATH}")

height, width = image.shape[:2]

# Read annotation
if not LABEL_PATH.exists():
    raise FileNotFoundError(f"Could not find label: {LABEL_PATH}")

with open(LABEL_PATH, "r") as file:
    lines = file.readlines()

# Draw original bounding boxes
for line in lines:
    values = line.strip().split()

    if len(values) != 5:
        continue

    class_id = int(values[0])
    center_x, center_y, box_width, box_height = map(float, values[1:])

    # Convert normalized YOLO coordinates to pixels
    x1 = int((center_x - box_width / 2) * width)
    y1 = int((center_y - box_height / 2) * height)
    x2 = int((center_x + box_width / 2) * width)
    y2 = int((center_y + box_height / 2) * height)

    # Keep coordinates inside the image
    x1 = max(0, min(x1, width - 1))
    y1 = max(0, min(y1, height - 1))
    x2 = max(0, min(x2, width - 1))
    y2 = max(0, min(y2, height - 1))

    class_name = CLASS_NAMES.get(class_id, "unknown")

    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

    cv2.putText(
        image,
        class_name,
        (x1, max(y1 - 10, 20)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

# Save preview
cv2.imwrite(str(OUTPUT_PATH), image)

print("ANNOTATION PREVIEW CREATED")
print("=" * 40)
print(f"Image: {IMAGE_PATH}")
print(f"Label: {LABEL_PATH}")
print(f"Output: {OUTPUT_PATH}")
print(f"Annotations found: {len(lines)}")
