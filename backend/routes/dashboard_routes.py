from datetime import datetime

from flask import Blueprint, jsonify, request
from sqlalchemy import func

from models.database import db
from models.entities import CropRecord, Farmer

dashboard_bp = Blueprint("dashboard_bp", __name__)


@dashboard_bp.get("/")
def get_dashboard_data():
    village = request.args.get("village")
    district = request.args.get("district")

    query = db.session.query(CropRecord, Farmer).join(Farmer, Farmer.id == CropRecord.farmer_id)
    if village:
        query = query.filter(Farmer.village == village)
    if district:
        query = query.filter(Farmer.district == district)

    records = query.order_by(CropRecord.created_at.desc()).all()
    total_scans = len(records)
    if total_scans == 0:
        return jsonify(
            {
                "total_scans": 0,
                "healthy_percent": 0,
                "disease_percent": 0,
                "crop_wise": {"cotton": 0, "sugarcane": 0},
                "high_risk_alerts": [],
                "recent_submissions": [],
                "trend": [],
            }
        )

    healthy_count = sum(1 for record, _ in records if record.prediction.lower() == "healthy")
    disease_count = total_scans - healthy_count

    cotton_count = sum(1 for record, _ in records if record.crop_type.lower() == "cotton")
    sugarcane_count = sum(1 for record, _ in records if record.crop_type.lower() == "sugarcane")

    high_risk = [
        {
            "record_id": record.id,
            "farmer_name": farmer.name,
            "village": farmer.village,
            "crop_type": record.crop_type,
            "prediction": record.prediction,
            "confidence": record.confidence,
            "severity": record.severity,
        }
        for record, farmer in records
        if record.severity == "High" or record.confidence >= 85
    ][:10]

    recent_submissions = [
        {
            "record_id": record.id,
            "farmer_name": farmer.name,
            "phone": farmer.phone,
            "village": farmer.village,
            "district": farmer.district,
            "crop_type": record.crop_type,
            "prediction": record.prediction,
            "confidence": record.confidence,
            "created_at": record.created_at.isoformat(),
        }
        for record, farmer in records[:15]
    ]

    trend_query = (
        db.session.query(
            func.date(CropRecord.created_at).label("date_key"),
            func.count(CropRecord.id).label("scan_count"),
        )
        .group_by(func.date(CropRecord.created_at))
        .order_by(func.date(CropRecord.created_at))
    )
    trend = [{"date": str(item.date_key), "scans": int(item.scan_count)} for item in trend_query.all()]

    return jsonify(
        {
            "total_scans": total_scans,
            "healthy_percent": round((healthy_count / total_scans) * 100, 2),
            "disease_percent": round((disease_count / total_scans) * 100, 2),
            "crop_wise": {"cotton": cotton_count, "sugarcane": sugarcane_count},
            "high_risk_alerts": high_risk,
            "recent_submissions": recent_submissions,
            "trend": trend,
            "generated_at": datetime.utcnow().isoformat(),
        }
    )
