
from pathlib import Path
from torchvision import datasets, transforms

# Find the main AgriScan-AI folder
BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_DIR = BASE_DIR / "datasets" / "splits"

def load_dataset(crop, split="train"):

    crop = crop.lower()
    split = split.lower()

    if crop not in ["cotton", "groundnut", "wheat"]:
        raise ValueError("Unsupported crop")

    if split not in ["train", "test"]:
        raise ValueError("Split must be train or test")

    dataset_path = DATASET_DIR / split / crop

    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )


    ])

    dataset = datasets.ImageFolder(
        root=str(dataset_path),
        transform=transform
    )

    return dataset



if __name__ == "__main__":
    for crop in ["cotton", "groundnut", "wheat"]:
        train_data = load_dataset(crop, "train")
        test_data = load_dataset(crop, "test")

        print(f"\n{crop.upper()}")
        print("Training images:", len(train_data))
        print("Testing images:", len(test_data))
        print("Classes:", train_data.classes)

