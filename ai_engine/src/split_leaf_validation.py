
import random
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SOURCE_DIR = PROJECT_ROOT / "datasets" / "leaf_validation"
OUTPUT_DIR = PROJECT_ROOT / "datasets" / "leaf_validation_splits"

CLASSES = ["leaf", "not_leaf"]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

random.seed(42)

for split in ["train", "test"]:
    for class_name in CLASSES:
        (OUTPUT_DIR / split / class_name).mkdir(
            parents=True, exist_ok=True
        )

for class_name in CLASSES:
    class_dir = SOURCE_DIR / class_name

    images = [
        file for file in class_dir.iterdir()
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS
    ]

    random.shuffle(images)

    split_index = int(len(images) * 0.8)
    train_images = images[:split_index]
    test_images = images[split_index:]

    for image in train_images:
        shutil.copy2(image, OUTPUT_DIR / "train" / class_name / image.name)

    for image in test_images:
        shutil.copy2(image, OUTPUT_DIR / "test" / class_name / image.name)

    print(
        f"{class_name}: {len(train_images)} training, "
        f"{len(test_images)} testing"
    )

print("\nDataset split completed!")
