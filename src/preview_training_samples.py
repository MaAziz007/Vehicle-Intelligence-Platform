
from pathlib import Path
import random
import cv2
from ultralytics import YOLO

ROOT = Path.cwd()

IMAGE_DIR = ROOT / "datasets/damage_detection/yolo_detection_dataset/images/train"
LABEL_DIR = ROOT / "datasets/damage_detection/yolo_detection_dataset/labels/train"
OUTPUT_DIR = ROOT / "outputs/training_annotation_review"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CLASS_NAMES = {
    0: "dent",
    1: "dislocation",
    2: "scratch",
    3: "shatter"
}

image_files = sorted(IMAGE_DIR.glob("*"))

random.seed(123)
selected_images = random.sample(image_files, min(5, len(image_files)))

for image_path in selected_images:

    image = cv2.imread(str(image_path))

    if image is None:
        continue

    height, width = image.shape[:2]

    label_path = LABEL_DIR / f"{image_path.stem}.txt"

    if label_path.exists():

        for line in label_path.read_text().splitlines():

            if not line.strip():
                continue

            values = line.split()

            class_id = int(values[0])
            x_center, y_center, box_width, box_height = map(float, values[1:])

            x1 = int((x_center - box_width / 2) * width)
            y1 = int((y_center - box_height / 2) * height)
            x2 = int((x_center + box_width / 2) * width)
            y2 = int((y_center + box_height / 2) * height)

            class_name = CLASS_NAMES[class_id]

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

    output_path = OUTPUT_DIR / image_path.name
    cv2.imwrite(str(output_path), image)

    print(f"Saved: {output_path}")

print("\nTraining annotation previews generated successfully.")
