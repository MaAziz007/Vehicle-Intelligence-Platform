
from ultralytics import YOLO

DATA_YAML = (
    "datasets/damage_detection/"
    "yolo_detection_dataset/data.yaml"
)

print("LOADING PRETRAINED YOLO11 DETECTION MODEL")
print("=" * 50)

model = YOLO("yolo11n.pt")

print("\nMODEL LOADED SUCCESSFULLY")
print("Starting damage detection training...\n")

results = model.train(
    data=DATA_YAML,
    epochs=30,
    imgsz=416,
    batch=2,
    device="cpu",
    workers=0,
    patience=8,
    project="outputs/damage_detection_training",
    name="yolo11n_damage",
    exist_ok=True,
    save=True,
    plots=True,
    pretrained=True,
    cache=False
)

print("\nTRAINING COMPLETED")
print("=" * 50)
print("Best model and last model checkpoints have been saved.")
