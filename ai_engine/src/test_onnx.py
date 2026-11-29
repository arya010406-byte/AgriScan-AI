import json
import numpy as np
import onnxruntime as ort
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "ai_engine" / "onnx_models"

crop = input("Enter crop (cotton/groundnut/wheat): ").lower()
image_path = input("Enter image path: ")

model_path = MODEL_DIR / f"{crop}_model.onnx"
classes_path = MODEL_DIR / f"{crop}_classes.json"

with open(classes_path, "r") as file:
    classes = json.load(file)

image = Image.open(image_path).convert("RGB")
image = image.resize(
    (224, 224),
    Image.Resampling.BILINEAR
)

image = np.array(image).astype(np.float32) / 255.0

mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
std = np.array([0.229, 0.224, 0.225], dtype=np.float32)

image = (image - mean) / std
image = np.transpose(image, (2, 0, 1))
image = np.expand_dims(image, axis=0).astype(np.float32)

session = ort.InferenceSession(str(model_path))
input_name = session.get_inputs()[0].name

outputs = session.run(None, {input_name: image})

probabilities = np.exp(outputs[0][0] - np.max(outputs[0][0]))
probabilities /= probabilities.sum()

prediction = int(np.argmax(probabilities))

print("\n===== AGRISCAN AI RESULT =====")
print("Crop:", crop)
print("Disease:", classes[prediction])
print("Confidence:", round(float(probabilities[prediction]) * 100, 2), "%")