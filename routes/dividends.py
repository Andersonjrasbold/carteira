# routes/dividends.py
from flask import Blueprint, render_template, redirect, url_for

bp = Blueprint("dividends", __name__, url_prefix="/dividends")

@bp.get("/")
def dividends_root():
    return redirect(url_for("dividends.calendar"))

@bp.get("/calendar")
def calendar():
    # MOCK: troque por query no banco (ex.: Dividend.query.all())
    dividends = [
        {"symbol": "BBAS3", "date_com": "2025-09-10", "date_ex": "2025-09-11", "payment_date": "2025-09-30", "amount": "0,35"},
        {"symbol": "ITUB4", "date_com": "2025-09-20", "date_ex": "2025-09-22", "payment_date": "2025-10-10", "amount": "0,27"},
    ]
    return render_template("dividends/calendar.html", dividends=dividends)
