# models/asset.py
from datetime import datetime
from sqlalchemy import func
from bd import db

class Asset(db.Model):
    __tablename__ = "assets"
    __table_args__ = (
        db.UniqueConstraint("ticker", name="uq_assets_ticker"),
        db.Index("ix_assets_ticker", "ticker"),
        db.Index("ix_assets_class", "asset_class"),
    )

    id = db.Column(db.BigInteger, primary_key=True)
    ticker = db.Column(db.String(20), nullable=False)  # ex.: PETR4, VALE3
    name = db.Column(db.String(120))
    asset_class = db.Column(db.String(30), nullable=False, server_default="EQUITY")  # EQUITY, ETF, FII, BDR...
    currency = db.Column(db.String(10), nullable=False, server_default="BRL")
    exchange = db.Column(db.String(30), nullable=False, server_default="B3")
    isin = db.Column(db.String(20))
    sector = db.Column(db.String(80))

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    # relations
    options = db.relationship("Option", back_populates="asset", cascade="all, delete-orphan")
    trades = db.relationship("Trade", back_populates="asset", lazy="dynamic")
    positions = db.relationship("Position", back_populates="asset", lazy="dynamic")
    dividends = db.relationship("Dividend", back_populates="asset", lazy="dynamic")

    def __repr__(self):
        return f"<Asset {self.ticker}>"
