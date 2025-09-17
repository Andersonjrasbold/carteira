# models/broker.py
from sqlalchemy import func
from bd import db

class Broker(db.Model):
    __tablename__ = "brokers"
    __table_args__ = (db.UniqueConstraint("name", name="uq_brokers_name"),)

    id = db.Column(db.BigInteger, primary_key=True)
    name = db.Column(db.String(80), nullable=False)  # ex.: CLEAR, XP, BTG, RICO
    code = db.Column(db.String(20))  # opcional: código interno/cvm

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    trades = db.relationship("Trade", back_populates="broker", lazy="dynamic")

    def __repr__(self):
        return f"<Broker {self.name}>"
