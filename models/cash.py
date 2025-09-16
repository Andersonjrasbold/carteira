# models/cash.py
from datetime import datetime, date
import calendar
from decimal import Decimal
from flask import current_app
from bd import db

class CashEntry(db.Model):
    __tablename__ = "cash_entries"

    id = db.Column(db.Integer, primary_key=True)
    kind = db.Column(db.String(3), nullable=False)  # 'IN' (entrada) ou 'OUT' (saída)
    description = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(60))
    date = db.Column(db.Date, nullable=False, index=True)
    amount = db.Column(db.Numeric(14, 2), nullable=False)  # positivo sempre; o tipo define o sinal na UI
    notes = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def sign_amount(self) -> Decimal:
        """Retorna o valor com sinal: + para IN, - para OUT (para saldos)."""
        val = Decimal(self.amount or 0)
        return val if self.kind == "IN" else -val


# ------- utilidades -------

def parse_brl_to_decimal(txt: str) -> Decimal:
    """Converte 'R$ 1.234,56' -> Decimal('1234.56'). Aceita vazio."""
    if not txt:
        return Decimal("0")
    s = str(txt).replace("R$", "").replace(" ", "").replace(".", "").replace(",", ".")
    try:
        return Decimal(s)
    except Exception:
        current_app.logger.warning("parse_brl_to_decimal falhou para: %s", txt)
        return Decimal("0")


def add_months(d: date, n: int) -> date:
    """Soma n meses em d preservando o dia quando possível (ex.: 31 -> último dia do mês destino)."""
    m = d.month - 1 + n
    y = d.year + m // 12
    m = m % 12 + 1
    last_day = calendar.monthrange(y, m)[1]
    day = min(d.day, last_day)
    return date(y, m, day)
