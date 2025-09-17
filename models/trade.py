# models/trade.py
from sqlalchemy import func
from bd import db

class Trade(db.Model):
    __tablename__ = "trades"
    __table_args__ = (
        db.CheckConstraint("side IN ('BUY','SELL')", name="ck_trades_side"),
        db.CheckConstraint("quantity > 0", name="ck_trades_qty_pos"),
        db.CheckConstraint("price > 0", name="ck_trades_price_pos"),
        # exatamente um destino: asset OU option
        db.CheckConstraint(
            "(CASE WHEN asset_id IS NOT NULL THEN 1 ELSE 0 END + CASE WHEN option_id IS NOT NULL THEN 1 ELSE 0 END) = 1",
            name="ck_trades_one_target"
        ),
        db.Index("ix_trades_date", "trade_date"),
        db.Index("ix_trades_asset", "asset_id"),
        db.Index("ix_trades_option", "option_id"),
    )

    id = db.Column(db.BigInteger, primary_key=True)
    trade_date = db.Column(db.Date, nullable=False)
    settlement_date = db.Column(db.Date)
    side = db.Column(db.String(4), nullable=False)  # BUY / SELL

    asset_id = db.Column(db.BigInteger, db.ForeignKey("assets.id", ondelete="RESTRICT"))
    option_id = db.Column(db.BigInteger, db.ForeignKey("options.id", ondelete="RESTRICT"))

    quantity = db.Column(db.Numeric(18, 6), nullable=False)
    price = db.Column(db.Numeric(18, 6), nullable=False)
    fees = db.Column(db.Numeric(18, 6), nullable=False, server_default="0")

    broker_id = db.Column(db.BigInteger, db.ForeignKey("brokers.id", ondelete="SET NULL"))
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    # relations
    asset = db.relationship("Asset", back_populates="trades")
    option = db.relationship("Option", back_populates="trades")
    broker = db.relationship("Broker", back_populates="trades")

    def __repr__(self):
        target = self.asset_id or self.option_id
        return f"<Trade {self.side} {self.quantity}@{self.price} target={target}>"
