
import cv2
import numpy as np
import onnxruntime as ort
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "yolo11n.onnx"

VEHICLE_CLASSES = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}

session = ort.InferenceSession(
    str(MODEL_PATH),
    providers=["CPUExecutionProvider"]
)

input_name = session.get_inputs()[0].name


def detect_vehicle(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Could not read the image.")

    original_height, original_width = image.shape[:2]

    input_size = 320
    scale = min(input_size / original_width, input_size / original_height)

    new_width = int(original_width * scale)
    new_height = int(original_height * scale)

    resized = cv2.resize(image, (new_width, new_height))

    padded = np.full((input_size, input_size, 3), 114, dtype=np.uint8)

    pad_x = (input_size - new_width) // 2
    pad_y = (input_size - new_height) // 2

    padded[pad_y:pad_y + new_height, pad_x:pad_x + new_width] = resized

    image_input = cv2.cvtColor(padded, cv2.COLOR_BGR2RGB)
    image_input = image_input.transpose(2, 0, 1)
    image_input = np.expand_dims(image_input, axis=0)
    image_input = image_input.astype(np.float32) / 255.0

    outputs = session.run(None, {input_name: image_input})

    predictions = outputs[0][0].T

    boxes = []
    scores = []
    class_ids = []

    for prediction in predictions:
        class_scores = prediction[4:]
        class_id = int(np.argmax(class_scores))
        confidence = float(class_scores[class_id])

        if class_id not in VEHICLE_CLASSES or confidence < 0.10:
            continue

        center_x, center_y, width, height = prediction[:4]

        x1 = (center_x - width / 2 - pad_x) / scale
        y1 = (center_y - height / 2 - pad_y) / scale
        x2 = (center_x + width / 2 - pad_x) / scale
        y2 = (center_y + height / 2 - pad_y) / scale

        x1 = max(0, min(original_width, int(x1)))
        y1 = max(0, min(original_height, int(y1)))
        x2 = max(0, min(original_width, int(x2)))
        y2 = max(0, min(original_height, int(y2)))

        boxes.append([x1, y1, x2 - x1, y2 - y1])
        scores.append(confidence)
        class_ids.append(class_id)

    indices = cv2.dnn.NMSBoxes(boxes, scores, 0.10, 0.45)

    detections = []

    if len(indices) > 0:
        for index in np.array(indices).flatten():
            detections.append({
                "vehicle_type": VEHICLE_CLASSES[class_ids[index]],
                "confidence": round(scores[index], 3)
            })

    return detections


if __name__ == "__main__":
    image_path = input("Enter the vehicle image path: ")

    try:
        predictions = detect_vehicle(image_path)
        print("\nVehicle Detection Results:")

        if predictions:
            for item in predictions:
                print(item)
        else:
            print("No supported vehicle detected.")

    except Exception as error:
        print("Error:", error)
