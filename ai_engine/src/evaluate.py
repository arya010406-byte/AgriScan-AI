
import sys
from pathlib import Path

import torch
from torch.utils.data import DataLoader
from sklearn.metrics import classification_report, confusion_matrix

# Locate project folders
SRC_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC_DIR))

from model import AgriScanModel
from dataset import load_dataset


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "ai_engine" / "saved_models"

DEVICE = torch.device("cpu")

CROPS = ["cotton", "groundnut", "wheat"]


def evaluate_crop(crop):

    print(f"\n===== {crop.upper()} EVALUATION =====")

    dataset = load_dataset(crop, "test")

    loader = DataLoader(
        dataset,
        batch_size=16,
        shuffle=False,
        num_workers=0
    )

    checkpoint = torch.load(
        MODEL_DIR / f"{crop}_model.pth",
        map_location=DEVICE,
        weights_only=True
    )

    classes = checkpoint["classes"]

    model = AgriScanModel(num_classes=len(classes))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    actual = []
    predicted = []

    with torch.no_grad():
        for images, labels in loader:

            outputs = model(images)
            predictions = torch.argmax(outputs, dim=1)

            actual.extend(labels.tolist())
            predicted.extend(predictions.tolist())

    print("\nClassification Report:")
    print(
        classification_report(
            actual,
            predicted,
            labels=list(range(len(classes))),
            target_names=classes,
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(confusion_matrix(actual, predicted))


if __name__ == "__main__":

    for crop in CROPS:
        evaluate_crop(crop)

    print("\nAll evaluations completed!")
