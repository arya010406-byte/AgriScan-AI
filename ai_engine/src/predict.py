
import sys
from pathlib import Path

import torch
from PIL import Image
from torchvision import transforms

# Add the src folder to Python's import path
SRC_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC_DIR))

from model import AgriScanModel


BASE_DIR = Path(__file__).resolve().parents[2]
print("PROJECT ROOT:", BASE_DIR)
MODEL_DIR = BASE_DIR / "ai_engine" / "saved_models"

DEVICE = torch.device("cpu")

TRANSFORM = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def predict_disease(image_path, crop):

    crop = crop.lower()

    if crop not in ["cotton", "groundnut", "wheat"]:
        raise ValueError("Unsupported crop")

    model_path = MODEL_DIR / f"{crop}_model.pth"

    checkpoint = torch.load(
        model_path,
        map_location=DEVICE,
        weights_only=True
    )

    classes = checkpoint["classes"]

    model = AgriScanModel(
        num_classes=len(classes)
    )

    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    image = Image.open(image_path).convert("RGB")
    image = TRANSFORM(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(image)
        probabilities = torch.softmax(outputs, dim=1)
        confidence, prediction = torch.max(probabilities, dim=1)

    result = classes[prediction.item()]

    print("\n===== AGRISCAN AI RESULT =====")
    print("Crop:", crop.capitalize())
    print("Prediction:", result)
    print(f"Model confidence: {confidence.item() * 100:.2f}%")


if __name__ == "__main__":

    crop = input("Enter crop (cotton/groundnut/wheat): ")
    image_path = input("Enter image path: ")

    predict_disease(image_path, crop)
