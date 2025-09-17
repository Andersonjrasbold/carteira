# models/position.py
from sqlalchemy import func
from bd import db

class Position(db.Model):
    __tablename__ = "positions"
    __table_args__ = (
        db.CheckConstraint("quantity >= 0", name="ck_positions_qty_nonneg"),
        db.CheckConstraint("avg_price >= 0", name="ck_positions_avg_price_nonneg"),
        db.CheckConstraint(
            "(CASE WHEN asset_id IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN option_id IS NOT NULL THEN 1 ELSE 0 END) = 1",
            name="ck_positions_one_target"
        ),
        db.UniqueConstraint("reference_date", "asset_id", name="uq_pos_date_asset"),
        db.UniqueConstraint("reference_date", "option_id", name="uq_pos_date_option"),
        db.Index("ix_positions_date", "reference_date"),
    )

    id = db.Column(db.BigInteger, primary_key=True)
    reference_date = db.Column(db.Date, nullable=False)

    asset_id = db.Column(db.BigInteger, db.ForeignKey("assets.id", ondelete="CASCADE"))
    option_id = db.Column(db.BigInteger, db.ForeignKey("options.id", ondelete="CASCADE"))

    quantity = db.Column(db.Numeric(18, 6), nullable=False, server_default="0")
    avg_price = db.Column(db.Numeric(18, 6), nullable=False, server_default="0")

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    # relations
    asset = db.relationship("Asset", back_populates="positions")
    option = db.relationship("Option", back_populates="positions")

    def __repr__(self):
        tgt = self.asset_id or self.option_id
        return f"<Position {self.reference_date} target={tgt} qty={self.quantity}>"
