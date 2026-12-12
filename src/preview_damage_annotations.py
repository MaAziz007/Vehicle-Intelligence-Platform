
from pathlib import Path
from PIL import Image, ImageDraw
import random

ROOT = Path("datasets/damage_detection/yolo_dataset")

IMAGE_FOLDER = ROOT / "images"
LABEL_FOLDER = ROOT / "labels"

OUTPUT = Path("outputs/damage_annotation_preview")
OUTPUT.mkdir(parents=True, exist_ok=True)

CLASS_NAMES = {
    0: "Dent",
    1: "Dislocation",
    2: "Scratch",
    3: "Shatter"
}

random.seed(42)

for split in ["train", "val"]:

    images = list((IMAGE_FOLDER / split).glob("*"))

    if not images:
        continue

    # Preview up to 5 images per split
    selected_images = random.sample(
        images, min(5, len(images))
    )

    print(f"\nPREVIEWING {split.upper()} IMAGES")

    for image_path in selected_images:

        label_path = (
            LABEL_FOLDER / split /
            (image_path.stem + ".txt")
        )

        image = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(image)

        if label_path.exists():

            lines = label_path.read_text(
                encoding="utf-8"
            ).strip().splitlines()

            for line in lines:

                values = line.split()

                class_id = int(values[0])
                coordinates = [
                    float(value) for value in values[1:]
                ]

                points = []

                for i in range(0, len(coordinates), 2):
                    x = coordinates[i] * image.width
                    y = coordinates[i + 1] * image.height
                    points.append((x, y))

                if len(points) >= 3:

                    draw.polygon(
                        points,
                        outline="red",
                        width=3
                    )

                    draw.text(
                        points[0],
                        CLASS_NAMES[class_id],
                        fill="yellow",
                        stroke_width=2,
                        stroke_fill="black"
                    )

        output_path = OUTPUT / f"{split}_{image_path.name}"

        image.save(output_path)

        print("Saved:", output_path)

print("\nANNOTATION PREVIEWS CREATED")
