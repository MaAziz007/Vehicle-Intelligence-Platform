
import cv2
from pathlib import Path

image_path = Path(
    "datasets/damage_detection/yolo_detection_dataset/images/val/1.jpg"
)

label_path = Path(
    "datasets/damage_detection/yolo_detection_dataset/labels/val/1.txt"
)

image = cv2.imread(str(image_path))

if image is None:
    raise FileNotFoundError("Could not load image.")

height, width = image.shape[:2]

class_names = {
    0: "dent",
    1: "dislocation",
    2: "scratch",
    3: "shatter"
}

lines = label_path.read_text().strip().splitlines()

for line in lines:
    values = line.split()

    class_id = int(values[0])
    x_center, y_center, box_width, box_height = map(float, values[1:])

    # Convert normalized coordinates to pixel coordinates
    x_center *= width
    y_center *= height
    box_width *= width
    box_height *= height

    x1 = int(x_center - box_width / 2)
    y1 = int(y_center - box_height / 2)
    x2 = int(x_center + box_width / 2)
    y2 = int(y_center + box_height / 2)

    label = class_names[class_id]

    cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 2)

    cv2.putText(
        image,
        label,
        (x1, max(y1 - 10, 20)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )

output_dir = Path("outputs/detection_label_review")
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "validation_1.jpg"

cv2.imwrite(str(output_path), image)

print("Image dimensions:", width, "x", height)
print("Bounding boxes drawn:", len(lines))
print("Saved visualization:", output_path)
