# routes/dividends.py
from flask import Blueprint, render_template, request
from providers.mock import MockDividends

bp = Blueprint("dividends", __name__)

@bp.route("/calendar")
def calendar():
    ticker = request.args.get("t", "PETR4")
    events = MockDividends().dividends(ticker)
    return render_template("dividends/calendar.html", events=events, ticker=ticker)
