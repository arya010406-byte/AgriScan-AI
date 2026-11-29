
import json
import numpy as np
import onnxruntime as ort
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated

from pathlib import Path
from PIL import Image

from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "ai_engine" / "onnx_models"

LEAF_MODEL_PATH = MODEL_DIR / "leaf_validator.onnx"


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
@permission_classes([IsAuthenticated])
def predict_disease(request):
    crop = request.data.get('crop', '').lower()
    image_file = request.FILES.get('image')

    if crop not in ['cotton', 'groundnut', 'wheat']:
        return Response({
            'error': 'Invalid crop. Choose cotton, groundnut or wheat.'
        }, status=400)

    if not image_file:
        return Response({
            'error': 'Please upload a leaf image.'
        }, status=400)
    if image_file.size > 5 * 1024 * 1024:
        return Response({
            'error': 'Image size must be less than 5 MB.'
        }, status=400)

    model_path = MODEL_DIR / f"{crop}_model.onnx"
    classes_path = MODEL_DIR / f"{crop}_classes.json"

    if not LEAF_MODEL_PATH.exists():
        return Response({
            'error': 'Leaf validation model not found.'
        }, status=500)

    if not model_path.exists() or not classes_path.exists():
        return Response({
            'error': 'AI disease model files not found.'
        }, status=500)

    try:
        # Load image
        image = Image.open(image_file).convert('RGB')

        image = image.resize(
            (224, 224),
            Image.Resampling.BILINEAR
        )

        image = np.array(image).astype(np.float32) / 255.0

        # Normalize image
        mean = np.array(
            [0.485, 0.456, 0.406],
            dtype=np.float32
        )

        std = np.array(
            [0.229, 0.224, 0.225],
            dtype=np.float32
        )

        image = (image - mean) / std

        image = np.transpose(image, (2, 0, 1))
        image = np.expand_dims(image, axis=0).astype(np.float32)

        # STEP 1: Validate leaf image
        leaf_session = ort.InferenceSession(
            str(LEAF_MODEL_PATH),
            providers=['CPUExecutionProvider']
        )

        leaf_input = leaf_session.get_inputs()[0].name

        leaf_outputs = leaf_session.run(
            None,
            {leaf_input: image}
        )

        leaf_probabilities = np.exp(
            leaf_outputs[0][0] - np.max(leaf_outputs[0][0])
        )

        leaf_probabilities /= leaf_probabilities.sum()

        leaf_prediction = int(np.argmax(leaf_probabilities))

        # Class order: 0 = leaf, 1 = not_leaf
        leaf_confidence = round(
            float(leaf_probabilities[leaf_prediction]) * 100, 2
        )

        if leaf_prediction == 1:
            return Response({
                'error': 'This does not appear to be a leaf. Please upload a clear cotton, groundnut or wheat leaf image.',
                'prediction': 'not_leaf',
                'confidence': leaf_confidence
            }, status=400)

        # STEP 2: Run crop disease detection
        with open(classes_path, 'r') as file:
            classes = json.load(file)

        disease_session = ort.InferenceSession(
            str(model_path),
            providers=['CPUExecutionProvider']
        )

        disease_input = disease_session.get_inputs()[0].name

        disease_outputs = disease_session.run(
            None,
            {disease_input: image}
        )

        probabilities = np.exp(
            disease_outputs[0][0] - np.max(disease_outputs[0][0])
        )

        probabilities /= probabilities.sum()

        prediction = int(np.argmax(probabilities))

        return Response({
            'crop': crop,
            'is_leaf': True,
            'leaf_confidence': leaf_confidence,
            'disease': classes[prediction],
            'confidence': round(
                float(probabilities[prediction]) * 100, 2
            )
        })

    except Exception as error:
        return Response({
            'error': str(error)
        }, status=500)
