# models/dividend.py
from bd import db
from datetime import date

class Dividend(db.Model):
    __tablename__ = "dividends"
    id = db.Column(db.Integer, primary_key=True)
    ticker = db.Column(db.String(20), index=True, nullable=False)
    type = db.Column(db.String(20), default="DIVIDEND")  # DIVIDEND/JCP/etc.
    amount_per_share = db.Column(db.Numeric(18,6), nullable=False)
    date_com = db.Column(db.Date, index=True)
    date_ex = db.Column(db.Date, index=True)
    pay_date = db.Column(db.Date, index=True)
    currency = db.Column(db.String(6), default="BRL")
