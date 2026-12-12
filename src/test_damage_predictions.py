
from ultralytics import YOLO
from pathlib import Path

# Path to the best trained model
MODEL_PATH = (
    "runs/segment/outputs/damage_training/"
    "yolo11n_seg_damage/weights/best.pt"
)

# Validation images
IMAGE_PATH = (
    "datasets/damage_detection/"
    "yolo_dataset/images/val"
)

# Check that the required files exist
if not Path(MODEL_PATH).exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not Path(IMAGE_PATH).exists():
    raise FileNotFoundError(f"Images not found: {IMAGE_PATH}")

print("\nLOADING TRAINED DAMAGE MODEL")
print("=" * 50)

model = YOLO(MODEL_PATH)

print("Model loaded successfully!")
print("Classes:", model.names)

print("\nRUNNING DAMAGE PREDICTIONS")
print("=" * 50)

results = model.predict(
    source=IMAGE_PATH,
    imgsz=416,
    conf=0.25,
    device="cpu",
    save=True,
    save_txt=True,
    save_conf=True,
    project="outputs/damage_predictions",
    name="validation_conf025",
    exist_ok=True
)

print("\nPREDICTION SUMMARY")
print("=" * 50)

for result in results:
    print("\nImage:", Path(result.path).name)

    if result.boxes is None or len(result.boxes) == 0:
        print("No damage detected.")
        continue

    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        print(
            "Detected:",
            model.names[class_id],
            "| Confidence:",
            round(confidence, 3)
        )

print("\nPREDICTIONS COMPLETED")
