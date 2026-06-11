from flask import Blueprint, current_app, jsonify, request

from models.database import db
from models.entities import CropRecord, Farmer
from services.prediction_service import predict_crop_disease
from utils.file_utils import save_uploaded_file

form_bp = Blueprint("form_bp", __name__)


@form_bp.post("/")
def submit_form():
    try:
        payload = request.form
        image = request.files.get("image")
        if image is None:
            return jsonify({"error": "image file is required"}), 400

        required_fields = [
            "name",
            "phone",
            "village",
            "district",
            "state",
            "language",
            "crop_type",
            "crop_age",
            "land_area",
            "irrigation_type",
            "soil_type",
            "weather",
        ]
        missing = [field for field in required_fields if not payload.get(field)]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        farmer = Farmer.query.filter_by(phone=payload["phone"]).first()
        if farmer is None:
            farmer = Farmer(
                name=payload["name"],
                phone=payload["phone"],
                village=payload["village"],
                district=payload["district"],
                state=payload["state"],
                language=payload["language"],
            )
            db.session.add(farmer)
            db.session.flush()

        image_path = save_uploaded_file(image, current_app.config["UPLOAD_FOLDER"])
        prediction = predict_crop_disease(
            crop_type=payload["crop_type"],
            image_path=image_path,
            language=payload["language"],
        )

        record = CropRecord(
            farmer_id=farmer.id,
            crop_type=payload["crop_type"],
            crop_age=int(payload["crop_age"]),
            land_area=float(payload["land_area"]),
            irrigation_type=payload["irrigation_type"],
            soil_type=payload["soil_type"],
            weather=payload["weather"],
            fertilizer=payload.get("fertilizer", ""),
            pesticide=payload.get("pesticide", ""),
            image_path=image_path,
            symptoms=payload.get("symptoms", ""),
            prediction=prediction["disease_name"],
            confidence=prediction["confidence"],
            severity=prediction["severity"],
            suggested_action=prediction["suggested_action"],
            recommendation=prediction["recommendation"],
        )

        db.session.add(record)
        db.session.commit()

        return jsonify(
            {
                "success": True,
                "farmer_id": farmer.id,
                "record_id": record.id,
                "prediction": prediction,
            }
        ), 201
    except Exception as exc:
        db.session.rollback()
        return jsonify({"success": False, "error": str(exc)}), 500
