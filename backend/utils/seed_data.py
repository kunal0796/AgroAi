from datetime import datetime, timedelta
import random

from models.database import db
from models.entities import CropRecord, Farmer


def seed_demo_data():
    if CropRecord.query.count() >= 10:
        return

    farmers = [
        ("Ramesh Patil", "9000000001", "Niphad", "Nashik", "Maharashtra", "Marathi"),
        ("Sunita More", "9000000002", "Baramati", "Pune", "Maharashtra", "Marathi"),
        ("Mahesh Jadhav", "9000000003", "Phaltan", "Satara", "Maharashtra", "Marathi"),
        ("Ravi Sharma", "9000000004", "Khandwa", "Khandwa", "Madhya Pradesh", "Hindi"),
        ("Anita Verma", "9000000005", "Burhanpur", "Burhanpur", "Madhya Pradesh", "Hindi"),
    ]
    diseases = ["Healthy", "Whitefly", "Bollworm", "Mosaic", "RedRot"]

    farmer_rows = []
    for row in farmers:
        existing = Farmer.query.filter_by(phone=row[1]).first()
        if existing:
            farmer_rows.append(existing)
            continue
        farmer = Farmer(
            name=row[0],
            phone=row[1],
            village=row[2],
            district=row[3],
            state=row[4],
            language=row[5],
        )
        db.session.add(farmer)
        farmer_rows.append(farmer)
    db.session.flush()

    for i in range(10):
        farmer = random.choice(farmer_rows)
        crop_type = "Cotton" if i % 2 == 0 else "Sugarcane"
        prediction = random.choice(diseases if crop_type == "Cotton" else ["Healthy", "Mosaic", "RedRot"])
        confidence = round(random.uniform(62, 96), 2)
        severity = "High" if (prediction != "Healthy" and confidence > 84) else "Medium" if prediction != "Healthy" else "Low"
        created = datetime.utcnow() - timedelta(days=(10 - i))
        record = CropRecord(
            farmer_id=farmer.id,
            crop_type=crop_type,
            crop_age=random.randint(30, 180),
            land_area=round(random.uniform(1.2, 8.5), 2),
            irrigation_type=random.choice(["Drip", "Flood", "Rain-fed"]),
            soil_type=random.choice(["Black", "Red", "Sandy"]),
            weather=random.choice(["Hot", "Humid", "Rainy"]),
            fertilizer="NPK + Organic compost",
            pesticide="Neem oil spray",
            image_path=f"demo/demo_{i+1}.jpg",
            symptoms="Leaf spots, wilting",
            prediction=prediction,
            confidence=confidence,
            severity=severity,
            suggested_action="Demo action",
            recommendation="Demo recommendation",
            created_at=created,
        )
        db.session.add(record)

    db.session.commit()
