
from ultralytics import YOLO
from pathlib import Path

# Dataset configuration
DATA_YAML = (
    "datasets/damage_detection/yolo_dataset/data.yaml"
)

# Load pretrained YOLO segmentation model
model = YOLO("yolo11n-seg.pt")

print("\nSTARTING VEHICLE DAMAGE MODEL TRAINING")
print("=" * 55)

results = model.train(
    data=DATA_YAML,

    # Initial trial training
    epochs=10,

    # Image resolution
    imgsz=416,

    # CPU-friendly batch size
    batch=2,

    # Force CPU training
    device="cpu",

    # Windows multiprocessing setting
    workers=0,

    # Stop early if validation stops improving
    patience=5,

    # Save training results
    project="outputs/damage_training",
    name="yolo11n_seg_damage",
    exist_ok=True,

    # Save model checkpoints and plots
    save=True,
    plots=True,

    # Use pretrained weights
    pretrained=True,

    # Do not cache the entire dataset in memory
    cache=False
)

print("\nTRAINING COMPLETED")
print("Check outputs/damage_training/yolo11n_seg_damage/")
