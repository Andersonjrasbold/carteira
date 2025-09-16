# models/position.py
from bd import db

class Position(db.Model):
    __tablename__ = "positions"
    id = db.Column(db.Integer, primary_key=True)
    symbol = db.Column(db.String(30), index=True, nullable=False)
    qty = db.Column(db.Integer, nullable=False)
    avg_price = db.Column(db.Numeric(18,4), nullable=False)
    is_option = db.Column(db.Boolean, default=False)
