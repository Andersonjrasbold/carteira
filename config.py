# config.py
from os import getenv
class Config:
    SQLALCHEMY_DATABASE_URI = getenv("DATABASE_URL", "sqlite:///carteira.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = getenv("SECRET_KEY", "dev")
    PROVIDER = getenv("PROVIDER", "mock")  # mock | brapi | b3
