import logging
import os
from flask import Flask
from flask_cors import CORS

from models.database import db
from routes.prediction_routes import prediction_bp
from routes.form_routes import form_bp
from routes.dashboard_routes import dashboard_bp
from utils.seed_data import seed_demo_data


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///agroai.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["UPLOAD_FOLDER"] = os.getenv("UPLOAD_FOLDER", "uploads")
    app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    with app.app_context():
        db.create_all()
        seed_demo_data()

    app.register_blueprint(prediction_bp, url_prefix="/predict")
    app.register_blueprint(form_bp, url_prefix="/submit-form")
    app.register_blueprint(dashboard_bp, url_prefix="/get-dashboard-data")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.errorhandler(Exception)
    def handle_error(error):
        app.logger.exception("Unhandled backend error: %s", error)
        return {"success": False, "error": "Internal server error"}, 500

    return app


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5001"))
    create_app().run(host="0.0.0.0", port=port, debug=False)
