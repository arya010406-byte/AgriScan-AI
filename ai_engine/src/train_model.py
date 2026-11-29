
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from pathlib import Path

from dataset import load_dataset
from model import AgriScanModel


BASE_DIR = Path(__file__).resolve().parents[2]
SAVE_DIR = BASE_DIR / "ai_engine" / "saved_models"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

DEVICE = torch.device("cpu")
EPOCHS = 10
BATCH_SIZE = 16

CROPS = ["cotton", "groundnut", "wheat"]


def train_crop(crop):

    print(f"\nTraining {crop.upper()} model...")

    train_data = load_dataset(crop, "train")
    test_data = load_dataset(crop, "test")

    train_loader = DataLoader(
        train_data,
        batch_size=BATCH_SIZE,
        shuffle=True,
        num_workers=0
    )

    test_loader = DataLoader(
        test_data,
        batch_size=BATCH_SIZE,
        shuffle=False,
        num_workers=0
    )

    model = AgriScanModel(
        num_classes=len(train_data.classes)
    ).to(DEVICE)
    # Freeze pretrained feature extraction layers
    for param in model.model.features.parameters():
        param.requires_grad = False

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=0.0001
    )

    for epoch in range(EPOCHS):

        model.train()
        total_loss = 0

        for images, labels in train_loader:

            images = images.to(DEVICE)
            labels = labels.to(DEVICE)

            optimizer.zero_grad()

            outputs = model(images)
            loss = criterion(outputs, labels)

            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        print(
            f"Epoch {epoch + 1}/{EPOCHS} "
            f"- Loss: {total_loss / len(train_loader):.4f}"
        )

    model.eval()
    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in test_loader:

            outputs = model(images)
            predictions = torch.argmax(outputs, dim=1)

            total += labels.size(0)
            correct += (predictions == labels).sum().item()

    accuracy = 100 * correct / total

    model_path = SAVE_DIR / f"{crop}_model.pth"

    torch.save({
        "model_state_dict": model.state_dict(),
        "classes": train_data.classes
    }, model_path)

    print(f"{crop.upper()} accuracy: {accuracy:.2f}%")
    print(f"Model saved: {model_path}")


if __name__ == "__main__":

    for crop in CROPS:
        train_crop(crop)

    print("\nAll crop models trained!")
