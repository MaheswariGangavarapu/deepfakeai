"""Prediction module for deepfake detection using CNN model"""

import numpy as np
import cv2
import os
import warnings

warnings.filterwarnings("ignore")

_model = None
MODEL_PATH = "models/cnn_model.h5"


def _load_model():
    """Lazy load the model on first use"""
    global _model

    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model not found at {MODEL_PATH}. Ensure cnn_model.h5 is in the models folder."
            )

        try:
            import tensorflow as tf
            _model = tf.keras.models.load_model(MODEL_PATH)
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {str(e)}")

    return _model


def predict_face(image_path):
    """
    Predict deepfake probability for a given face image.

    Args:
        image_path (str): Path to the face image

    Returns:
        float: Fake probability score (0.0 to 1.0)
    """

    try:
        # Load model on first use
        model = _load_model()

        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Cannot read image from {image_path}")

        # Convert BGR to RGB
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Resize to 128x128 (model input size)
        img = cv2.resize(img, (128, 128))

        # Normalize to [0, 1]
        img = img.astype(np.float32) / 255.0

        # Add batch dimension
        img = np.expand_dims(img, axis=0)

        # Predict
        pred = model.predict(img, verbose=0)

        # Extract score
        score = float(pred[0][0])

        # Clip to [0, 1]
        score = max(0.0, min(1.0, score))

        return score

    except Exception as e:
        raise RuntimeError(f"Error predicting {image_path}: {str(e)}")
