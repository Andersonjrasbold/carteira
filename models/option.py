# models/option.py
from bd import db
from datetime import date

class OptionSeries(db.Model):
    __tablename__ = "option_series"
    id = db.Column(db.Integer, primary_key=True)
    underlying_ticker = db.Column(db.String(20), index=True, nullable=False) # PETR4
    expiration = db.Column(db.Date, index=True, nullable=False)
    style = db.Column(db.String(8), default="American")  # ou "European"
    # ex.: série de vencimento M/N etc. (opcional: code root)

class OptionContract(db.Model):
    __tablename__ = "option_contracts"
    id = db.Column(db.Integer, primary_key=True)
    ticker = db.Column(db.String(30), unique=True, index=True, nullable=False)  # ex: PETRI28
    series_id = db.Column(db.Integer, db.ForeignKey("option_series.id"), index=True)
    right = db.Column(db.String(4), nullable=False)  # CALL | PUT
    strike = db.Column(db.Numeric(18,4), nullable=False)
    multiplier = db.Column(db.Integer, default=100)  # 100 ações por contrato
    series = db.relationship("OptionSeries", backref="contracts")
