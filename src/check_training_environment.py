
import sys
import torch
import ultralytics

print("\nTRAINING ENVIRONMENT CHECK")
print("=" * 50)

print("Python version:", sys.version)
print("PyTorch version:", torch.__version__)
print("Ultralytics version:", ultralytics.__version__)

print("\nCUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU name:", torch.cuda.get_device_name(0))
else:
    print("GPU not available. CPU training may be slower.")

print("\nENVIRONMENT CHECK COMPLETED")
