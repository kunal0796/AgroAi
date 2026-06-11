from datetime import datetime
from .database import db


class Farmer(db.Model):
    __tablename__ = "farmers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=False, unique=True)
    village = db.Column(db.String(120), nullable=False)
    district = db.Column(db.String(120), nullable=False)
    state = db.Column(db.String(120), nullable=False)
    language = db.Column(db.String(20), nullable=False, default="Hindi")

    crop_records = db.relationship("CropRecord", backref="farmer", lazy=True, cascade="all, delete-orphan")


class CropRecord(db.Model):
    __tablename__ = "crop_records"

    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey("farmers.id"), nullable=False)
    crop_type = db.Column(db.String(50), nullable=False)
    crop_age = db.Column(db.Integer, nullable=False)
    land_area = db.Column(db.Float, nullable=False)
    irrigation_type = db.Column(db.String(50), nullable=False)
    soil_type = db.Column(db.String(50), nullable=False)
    weather = db.Column(db.String(50), nullable=False)
    fertilizer = db.Column(db.String(250), nullable=True)
    pesticide = db.Column(db.String(250), nullable=True)
    image_path = db.Column(db.String(300), nullable=False)
    symptoms = db.Column(db.String(500), nullable=True)
    prediction = db.Column(db.String(120), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    suggested_action = db.Column(db.String(500), nullable=False)
    recommendation = db.Column(db.String(500), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
