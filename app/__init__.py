import os

from flask import Flask, send_from_directory
from werkzeug.exceptions import HTTPException

from .logging_config import logger
from .models import db
from .seed import seed_data


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///local.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
        if app.config.get("TESTING") is not True:
            seed_data()

    from .routes.account_routes import account_bp
    from .routes.transaction_routes import transaction_bp

    app.register_blueprint(account_bp)
    app.register_blueprint(transaction_bp)

    @app.route("/")
    def index():
        return {
            "name": "FinTrack API",
            "version": "1.0",
            "status": "running",
            "endpoints": {"accounts": "/api/accounts", "transactions": "/api/transactions"},
            "message": "Welcome to FinTrack — a lightweight financial transactions API",
        }

    @app.route("/favicon.ico")
    def favicon():
        return send_from_directory(
            os.path.join(app.root_path, "static"),
            "favicon.ico",
            mimetype="image/vnd.microsoft.icon",
        )

    @app.errorhandler(HTTPException)
    def handle_http_exception(e):
        logger.warning(f"[HTTP {e.code}] {e.description}")
        return {"error": e.description}, e.code

    @app.errorhandler(Exception)
    def handle_general_exception(e):
        import traceback

        tb = traceback.format_exc()
        logger.error(f"Unexpected error: {e}\n{tb}")
        return {"error": "An unexpected error occurred."}, 500

    return app
