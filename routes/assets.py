# routes/assets.py
from flask import Blueprint, render_template

# O nome EXATO que o bd.py está esperando:
bp = Blueprint("assets", __name__, url_prefix="/assets")

@bp.get("/")
def list_assets():
    # Pode trocar por render_template("assets/list.html") se já tiver o template
    return "Assets OK"
