# models/trade.py
from bd import db
from datetime import datetime

class Broker(db.Model):
    __tablename__ = "brokers"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True)

class Trade(db.Model):
    __tablename__ = "trades"
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    broker_id = db.Column(db.Integer, db.ForeignKey("brokers.id"))
    symbol = db.Column(db.String(30), index=True)  # ações e opções
    qty = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Numeric(18,4), nullable=False)
    side = db.Column(db.String(4), nullable=False)  # BUY | SELL
    fees = db.Column(db.Numeric(18,4), default=0)
    broker = db.relationship("Broker")
