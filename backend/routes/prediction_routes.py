from flask import Blueprint, current_app, jsonify, request

from services.prediction_service import predict_crop_disease
from utils.file_utils import save_uploaded_file

prediction_bp = Blueprint("prediction_bp", __name__)


@prediction_bp.post("/")
def predict():
    try:
        crop_type = request.form.get("crop_type", "").strip()
        language = request.form.get("language", "Hindi")
        image = request.files.get("image")

        if not crop_type:
            return jsonify({"error": "crop_type is required"}), 400
        if image is None:
            return jsonify({"error": "image file is required"}), 400

        image_path = save_uploaded_file(image, current_app.config["UPLOAD_FOLDER"])
        prediction = predict_crop_disease(crop_type=crop_type, image_path=image_path, language=language)
        return jsonify({"success": True, "result": prediction, "image_path": image_path}), 200
    except Exception as exc:
        return jsonify({"success": False, "error": str(exc)}), 500
