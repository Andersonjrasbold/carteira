# models/price.py
from bd import db
from datetime import date

class PriceDaily(db.Model):
    __tablename__ = "prices_daily"
    id = db.Column(db.Integer, primary_key=True)
    ticker = db.Column(db.String(20), index=True, nullable=False)
    date = db.Column(db.Date, index=True, nullable=False)
    close = db.Column(db.Numeric(18,4))
    open = db.Column(db.Numeric(18,4))
    high = db.Column(db.Numeric(18,4))
    low = db.Column(db.Numeric(18,4))
    volume = db.Column(db.BigInteger)
