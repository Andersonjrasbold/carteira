# models/dividend.py
from sqlalchemy import func
from bd import db

class Dividend(db.Model):
    __tablename__ = "dividends"
    __table_args__ = (
        db.CheckConstraint("kind IN ('DIVIDEND','JCP','SPECIAL','INTEREST','BONUS')", name="ck_div_kind"),
        db.CheckConstraint("value_per_share >= 0", name="ck_div_vps_nonneg"),
        db.Index("ix_dividends_ex_date", "ex_date"),
        db.Index("ix_dividends_pay_date", "pay_date"),
        db.UniqueConstraint("asset_id", "ex_date", "kind", name="uq_div_asset_ex_kind"),
    )

    id = db.Column(db.BigInteger, primary_key=True)
    asset_id = db.Column(db.BigInteger, db.ForeignKey("assets.id", ondelete="CASCADE"), nullable=False)

    announcement_date = db.Column(db.Date)
    com_date = db.Column(db.Date)
    ex_date = db.Column(db.Date, nullable=False)
    pay_date = db.Column(db.Date)
    record_date = db.Column(db.Date)

    value_per_share = db.Column(db.Numeric(18, 6), nullable=False)
    currency = db.Column(db.String(10), nullable=False, server_default="BRL")
    kind = db.Column(db.String(10), nullable=False, server_default="DIVIDEND")  # DIVIDEND/JCP/...

    source = db.Column(db.String(120))  # link/identificação opcional
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    # relations
    asset = db.relationship("Asset", back_populates="dividends")

    def __repr__(self):
        return f"<Dividend {self.asset_id} ex={self.ex_date} vps={self.value_per_share}>"
