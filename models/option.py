# models/option.py
from sqlalchemy import func
from bd import db

class Option(db.Model):
    __tablename__ = "options"
    __table_args__ = (
        db.CheckConstraint("option_type IN ('CALL','PUT')", name="ck_options_type"),
        db.CheckConstraint("style IN ('AMERICAN','EUROPEAN')", name="ck_options_style"),
        db.CheckConstraint("strike > 0", name="ck_options_strike_pos"),
        db.Index("ix_options_asset_exp", "asset_id", "expiration"),
        db.Index("ix_options_code", "code"),
        db.UniqueConstraint("code", name="uq_options_code"),  # código único B3 ajuda bastante
    )

    id = db.Column(db.BigInteger, primary_key=True)
    asset_id = db.Column(db.BigInteger, db.ForeignKey("assets.id", ondelete="RESTRICT"), nullable=False)
    code = db.Column(db.String(32), nullable=False)  # ex.: PETRL300 (B3)
    expiration = db.Column(db.Date, nullable=False)
    strike = db.Column(db.Numeric(14, 6), nullable=False)
    option_type = db.Column(db.String(4), nullable=False)  # CALL / PUT
    style = db.Column(db.String(10), nullable=False, server_default="AMERICAN")
    multiplier = db.Column(db.Integer, nullable=False, server_default="100")
    currency = db.Column(db.String(10), nullable=False, server_default="BRL")

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    # relations
    asset = db.relationship("Asset", back_populates="options")
    trades = db.relationship("Trade", back_populates="option", lazy="dynamic")
    positions = db.relationship("Position", back_populates="option", lazy="dynamic")

    def __repr__(self):
        return f"<Option {self.code} {self.option_type} {self.expiration}>"
