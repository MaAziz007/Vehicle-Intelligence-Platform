
from ultralytics import YOLO
from pathlib import Path

MODEL_PATH = (
    "runs/detect/outputs/damage_detection_training/"
    "yolo11n_damage/weights/best.pt"
)

IMAGE_PATH = (
    "datasets/damage_detection/"
    "yolo_detection_dataset/images/val"
)

print("LOADING TRAINED DAMAGE DETECTION MODEL")
print("=" * 50)

model = YOLO(MODEL_PATH)

print("Model loaded successfully!")
print("Classes:", model.names)

print("\nRUNNING PREDICTIONS")

results = model.predict(
    source=IMAGE_PATH,
    imgsz=416,
    conf=0.25,
    device="cpu",
    save=True,
    save_txt=True,
    save_conf=True,
    project="outputs/detection_predictions",
    name="validation_conf025",
    exist_ok=True
)

print("\nPREDICTION SUMMARY")
print("=" * 50)

for result in results:

    image_name = Path(result.path).name

    print(f"\nImage: {image_name}")

    if len(result.boxes) == 0:
        print("No damage detected.")
        continue

    for box in result.boxes:

        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        print(
            f"Detected: {model.names[class_id]} | "
            f"Confidence: {confidence:.3f}"
        )

print("\nPREDICTIONS COMPLETED")
