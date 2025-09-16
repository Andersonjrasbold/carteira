# routes/dashboard.py
from flask import Blueprint, render_template

bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")

@bp.get("/")
def view_dashboard():
    # Dados fake para o cartão da home
    data = {
        "valor_carteira": 0.00,
        "qtd_opcoes": 0,
        "valor_dividendos": 0.00,
    }
    return render_template("dashboard.html", **data)
