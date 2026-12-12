
from ultralytics import YOLO
from pathlib import Path

model = YOLO("yolo11n.pt")

VEHICLE_CLASSES = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}


def detect_vehicle(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    results = model.predict(
        source=str(image_path),
        conf=0.10,
        verbose=False
    )

    detections = []

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = round(float(box.conf[0]), 3)

            print(f"Detected: {class_name} | Confidence: {confidence}")

            if class_id in VEHICLE_CLASSES:
                detections.append({
                    "vehicle_type": VEHICLE_CLASSES[class_id],
                    "confidence": confidence
                })

    return detections


if __name__ == "__main__":
    image_path = input("Enter the vehicle image path: ")

    try:
        predictions = detect_vehicle(image_path)

        print("\nFinal Vehicle Detection Results:")
        if predictions:
            for item in predictions:
                print(item)
        else:
            print("No supported vehicle detected.")

    except Exception as error:
        print("Error:", error)
