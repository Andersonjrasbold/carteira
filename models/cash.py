# models/cash.py
from datetime import datetime, date
import calendar
from decimal import Decimal
from flask import current_app
from sqlalchemy import func  # p/ server_default on DB
from bd import db


class CashEntry(db.Model):
    __tablename__ = "cash_entries"

    # Constraints e índices no nível da tabela
    __table_args__ = (
        db.CheckConstraint("kind IN ('IN','OUT')", name="ck_cash_kind"),
        db.CheckConstraint("amount >= 0", name="ck_cash_amount_nonneg"),
        db.Index("ix_cash_date", "date"),
        db.Index("ix_cash_date_kind", "date", "kind"),
    )

    id = db.Column(db.BigInteger, primary_key=True)  # cresce melhor que Integer
    kind = db.Column(db.String(3), nullable=False)   # 'IN' ou 'OUT'
    description = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(60))
    date = db.Column(db.Date, nullable=False, index=True)
    amount = db.Column(db.Numeric(14, 2), nullable=False)  # sempre >= 0 (sinal é pelo kind)
    notes = db.Column(db.Text)

    # Use timezone=True e server_default para padronizar no DB
    created_at = db.Column(db.DateTime(timezone=True),
                           nullable=False,
                           server_default=func.now())
    updated_at = db.Column(db.DateTime(timezone=True),
                           nullable=False,
                           server_default=func.now(),
                           onupdate=func.now())

    def sign_amount(self) -> Decimal:
        """Valor com sinal para cálculo de saldo."""
        val = Decimal(self.amount or 0)
        return val if self.kind == "IN" else -val

    def __repr__(self):
        return f"<CashEntry id={self.id} kind={self.kind} date={self.date} amount={self.amount}>"


# ------- utilidades -------

def parse_brl_to_decimal(txt: str) -> Decimal:
    """Converte 'R$ 1.234,56' -> Decimal('1234.56'). Aceita vazio."""
    if not txt:
        return Decimal("0")
    s = str(txt).replace("R$", "").replace(" ", "").replace(".", "").replace(",", ".")
    try:
        return Decimal(s)
    except Exception:
        # cuidado: precisa de app context p/ current_app funcionar
        try:
            current_app.logger.warning("parse_brl_to_decimal falhou para: %s", txt)
        except Exception:
            pass
        return Decimal("0")


def add_months(d: date, n: int) -> date:
    """Soma n meses preservando o dia quando possível (ex.: 31 -> último dia do mês destino)."""
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    last_day = calendar.monthrange(y, m)[1]
    day = min(d.day, last_day)
    return date(y, m, day)
