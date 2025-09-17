# routes/dashboard.py
from flask import Blueprint, render_template

bp = Blueprint("dashboard", __name__)

@bp.get("/dashboard")
def view_dashboard():
    return render_template("dashboard.html")

# alias para quem chama url_for('dashboard.home') ou acessa "/"
@bp.get("/", endpoint="home")
def home():
    # renderiza o mesmo template; poderia chamar view_dashboard() se preferir
    return render_template("dashboard.html")
