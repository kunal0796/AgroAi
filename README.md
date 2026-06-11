# AgroAI Production Baseline

Production-ready farmer assistant with:
- React frontend (Hindi/Marathi localization)
- Flask backend (modular APIs + SQLite schema)
- TensorFlow image inference for Cotton and Sugarcane

## Backend Structure

`backend/`
- `routes/` -> API routes (`/predict`, `/submit-form`, `/get-dashboard-data`)
- `services/` -> ML inference pipeline
- `models/` -> DB models and schema
- `utils/` -> seed data + file helpers

## Database Schema

### `farmers`
- `id` (PK), `name`, `phone`, `village`, `district`, `state`, `language`

### `crop_records`
- `id` (PK), `farmer_id` (FK), `crop_type`, `crop_age`, `land_area`
- `irrigation_type`, `soil_type`, `weather`, `fertilizer`, `pesticide`
- `image_path`, `prediction`, `confidence`, `severity`
- `suggested_action`, `recommendation`, `created_at`

## Run Locally

### 1) Backend
```bash
cd backend
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-ml.txt
python app.py
```

Backend runs at `http://localhost:5000`.

### 2) Frontend
```bash
npm install
npm start
```

Frontend runs at `http://localhost:3000`.

## Environment Variables

Backend (`backend/.env`):
- `PORT=5000`
- `DATABASE_URL=sqlite:///agroai.db`
- `UPLOAD_FOLDER=uploads`

Frontend (`.env`):
- `REACT_APP_API_BASE_URL=http://localhost:5000`

## Notes

- `seed_demo_data()` inserts at least 10 demo records automatically.
- Sugarcane and Cotton models are selected dynamically by `crop_type`.
- Prediction output includes disease name, confidence, severity, localized action, and recommendation.
- TensorFlow requires Python 3.11 on Windows for this setup.

## Deployment

- Backend: Render / Railway / AWS Elastic Beanstalk
- Frontend: Vercel / Netlify
- Configure env vars in hosting dashboard and persist upload storage (S3 or equivalent) in production.
