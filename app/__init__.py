from flask import Flask, jsonify

from .extensions import init_extensions
from .routes.users import bp as users_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object("config.Config")
    init_extensions(app)
    _register_blueprints(app)
    _register_health_endpoint(app)
    return app


def _register_blueprints(app: Flask) -> None:
    app.register_blueprint(users_bp)


def _register_health_endpoint(app: Flask) -> None:
    @app.get("/")
    def health():
        return jsonify({"status": "healthy"})
