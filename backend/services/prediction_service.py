import os
from functools import lru_cache
from typing import Dict, Tuple

import cv2
import numpy as np
try:
    import tensorflow as tf
except Exception:
    tf = None


MODEL_BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "ml_models"))

MODEL_CONFIG = {
    "cotton": {
        "model_path": "efficientnet_cotton_final",
        "kind": "saved_model",
        "input_size": (224, 224),
        "labels": ["Whitefly", "Bollworm", "Healthy"],
    },
    "sugarcane": {
        "model_path": "sugarcane_model.keras",
        "kind": "keras",
        "input_size": (224, 224),
        "labels": ["Healthy", "Mosaic", "RedRot"],
    },
}


def _normalize_image(image_path: str, image_size: Tuple[int, int]) -> np.ndarray:
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Invalid image input")
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = cv2.resize(image, image_size)
    image = image.astype("float32") / 255.0
    return np.expand_dims(image, axis=0)


@lru_cache(maxsize=4)
def _load_model(crop_type: str):
    if tf is None:
        raise RuntimeError(
            "TensorFlow is not installed. Use Python 3.11 and run: pip install -r requirements-ml.txt"
        )
    crop = crop_type.lower()
    if crop not in MODEL_CONFIG:
        raise ValueError(f"Unsupported crop type: {crop_type}")

    config = MODEL_CONFIG[crop]
    model_file_path = os.path.join(MODEL_BASE_DIR, config["model_path"])
    if not os.path.exists(model_file_path):
        raise FileNotFoundError(f"Model not found: {model_file_path}")

    if config["kind"] == "saved_model":
        return tf.keras.layers.TFSMLayer(model_file_path, call_endpoint="serving_default")
    return tf.keras.models.load_model(model_file_path, compile=False)


def _get_severity(confidence: float, disease: str) -> str:
    if disease.lower() == "healthy":
        return "Low"
    if confidence >= 85:
        return "High"
    if confidence >= 65:
        return "Medium"
    return "Low"


def _localized_advice(language: str, disease: str, severity: str) -> Dict[str, str]:
    lang = (language or "Hindi").lower()
    is_hindi = "hindi" in lang or lang == "hi"

    if disease.lower() == "healthy":
        action_hi = "फसल स्वस्थ दिख रही है। नियमित निगरानी जारी रखें।"
        action_mr = "पीक निरोगी दिसत आहे. नियमित निरीक्षण सुरू ठेवा."
        rec_hi = "संतुलित NPK और जैविक खाद बनाए रखें।"
        rec_mr = "संतुलित NPK आणि सेंद्रिय खत सुरू ठेवा."
    else:
        action_hi = f"{disease} के संकेत मिले। गंभीरता: {severity}. प्रभावित क्षेत्र अलग करें और तुरंत उपचार करें।"
        action_mr = f"{disease} ची लक्षणे आढळली. तीव्रता: {severity}. बाधित भाग वेगळा करा आणि त्वरित उपचार करा."
        rec_hi = "अनुशंसित फफूंदनाशी/कीटनाशी का स्थानीय कृषि अधिकारी की सलाह से छिड़काव करें।"
        rec_mr = "स्थानिक कृषी अधिकाऱ्यांच्या सल्ल्याने शिफारसीय बुरशीनाशक/कीटकनाशक फवारणी करा."

    return {
        "suggested_action": action_hi if is_hindi else action_mr,
        "recommendation": rec_hi if is_hindi else rec_mr,
    }


def predict_crop_disease(crop_type: str, image_path: str, language: str = "Hindi") -> Dict[str, object]:
    crop = crop_type.lower().strip()
    if crop not in MODEL_CONFIG:
        raise ValueError("Crop type must be cotton or sugarcane")

    config = MODEL_CONFIG[crop]
    image_tensor = _normalize_image(image_path, config["input_size"])
    model = _load_model(crop)

    if config["kind"] == "saved_model":
        output = model(image_tensor)
        raw_pred = list(output.values())[0].numpy()
    else:
        raw_pred = model.predict(image_tensor, verbose=0)

    probabilities = tf.nn.softmax(raw_pred[0]).numpy()
    class_idx = int(np.argmax(probabilities))
    confidence = float(round(probabilities[class_idx] * 100, 2))
    disease_name = config["labels"][class_idx]
    severity = _get_severity(confidence, disease_name)
    advice = _localized_advice(language, disease_name, severity)

    return {
        "disease_name": disease_name,
        "confidence": confidence,
        "severity": severity,
        "suggested_action": advice["suggested_action"],
        "recommendation": advice["recommendation"],
    }
