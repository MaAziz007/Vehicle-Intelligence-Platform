
from ultralytics import YOLO

print("\nLOADING PRETRAINED YOLO SEGMENTATION MODEL")
print("=" * 50)

model = YOLO("yolo11n-seg.pt")

print("\nModel loaded successfully!")
print("Model type: YOLO11 Nano Segmentation")
print("Task:", model.task)

print("\nMODEL CHECK COMPLETED")
