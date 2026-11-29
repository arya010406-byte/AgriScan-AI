
import random
import shutil
from pathlib import Path

# Find the main AgriScan-AI project folder
BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "datasets" / "raw"
SPLIT_DIR = BASE_DIR / "datasets" / "splits"

CROPS = ["cotton", "wheat"]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

random.seed(42)

for crop in CROPS:
    crop_source = RAW_DIR / crop

    if not crop_source.exists():
        print(f"Missing dataset: {crop}")
        continue

    for category_dir in crop_source.iterdir():
        if not category_dir.is_dir():
            continue

        images = [
            file for file in category_dir.iterdir()
            if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS
        ]

        random.shuffle(images)

        split_index = int(len(images) * 0.8)
        train_images = images[:split_index]
        test_images = images[split_index:]

        for split_name, selected_images in [
            ("train", train_images),
            ("test", test_images)
        ]:
            destination = SPLIT_DIR / split_name / crop / category_dir.name
            destination.mkdir(parents=True, exist_ok=True)

            for image in selected_images:
                shutil.copy2(image, destination / image.name)

        print(
            f"{crop} / {category_dir.name}: "
            f"{len(train_images)} train, {len(test_images)} test"
        )

print("Dataset splitting completed!")
