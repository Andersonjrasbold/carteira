# routes/dashboard.py
from flask import Blueprint, render_template
from services.portfolio import portfolio_summary
from providers.mock import MockQuotes  # trocar por BrapiQuotes no prod

bp = Blueprint("dashboard", __name__)

@bp.route("/")
def home():
    data = portfolio_summary(MockQuotes())
    return render_template("dashboard.html", data=data)
