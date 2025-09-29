import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    DEFAULT_DB_PATH = BASE_DIR / "app.db"

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{DEFAULT_DB_PATH}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret")
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRES", "3600"))
    API_KEY = os.getenv("API_KEY", "dev-key")
    API_KEY_HEADER = os.getenv("API_KEY_HEADER", "X-API-Key")
