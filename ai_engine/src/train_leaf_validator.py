import numpy as np
import onnxruntime as ort

from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "ai_engine" / "onnx_models" / "leaf_validator.onnx"

session = ort.InferenceSession(
    str(MODEL_PATH),
    providers=["CPUExecutionProvider"]
)

def predict(image_path):
    image = Image.open(image_path).convert("RGB")
    image = image.resize((224, 224), Image.Resampling.BILINEAR)

    image = np.array(image).astype(np.float32) / 255.0

    mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
    std = np.array([0.229, 0.224, 0.225], dtype=np.float32)

    image = (image - mean) / std
    image = np.transpose(image, (2, 0, 1))
    image = np.expand_dims(image, axis=0).astype(np.float32)

    outputs = session.run(None, {"input": image})[0][0]

    probabilities = np.exp(outputs - np.max(outputs))
    probabilities /= probabilities.sum()

    classes = ["leaf", "not_leaf"]
    prediction = int(np.argmax(probabilities))

    print("Image:", image_path.name)
    print("Prediction:", classes[prediction])
    print("Confidence:", round(float(probabilities[prediction]) * 100, 2), "%")
    print("------------------------")


test_folder = BASE_DIR / "datasets" / "leaf_validation_splits" / "test"

predict(next((test_folder / "leaf").iterdir()))
predict(next((test_folder / "not_leaf").iterdir()))