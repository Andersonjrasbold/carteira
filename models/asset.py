# models/asset.py
from bd import db
from sqlalchemy import Enum

class AssetType(db.Enum):
    EQUITY = "EQUITY"
    FII = "FII"
    BDR = "BDR"
    ETF = "ETF"

class Asset(db.Model):
    __tablename__ = "assets"
    id = db.Column(db.Integer, primary_key=True)
    ticker = db.Column(db.String(20), unique=True, index=True, nullable=False)  # ex: PETR4
    name = db.Column(db.String(120))
    asset_type = db.Column(db.String(10), index=True)  # AssetType textual p/ simples
    currency = db.Column(db.String(6), default="BRL")
