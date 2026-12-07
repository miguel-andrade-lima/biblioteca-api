import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "chave-secreta-desenvolvimento"
    )

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        "jwt-chave-desenvolvimento"
    )

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{BASE_DIR / 'biblioteca.db'}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_ACCESS_TOKEN_EXPIRES = 3600