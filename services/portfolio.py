# services/portfolio.py
from bd import db
from models.position import Position
from decimal import Decimal
from typing import Dict

def portfolio_summary(quoter) -> Dict:
    positions = Position.query.all()
    total = Decimal("0")
    rows = []
    for p in positions:
        q = quoter.last_quote(p.symbol)
        mkt = Decimal(str(q["last"])) * p.qty
        pnl = (Decimal(str(q["last"])) - p.avg_price) * p.qty
        rows.append({
            "symbol": p.symbol,
            "qty": p.qty,
            "avg_price": float(p.avg_price),
            "last": float(q["last"]),
            "mkt_value": float(mkt),
            "pnl": float(pnl)
        })
        total += mkt
    return {"total_value": float(total), "lines": rows}
