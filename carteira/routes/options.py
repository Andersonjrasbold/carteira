# routes/options.py
from flask import Blueprint, render_template, request
from providers.mock import MockOptions

bp = Blueprint("options", __name__)

@bp.route("/chain")
def chain():
    underlying = request.args.get("u", "PETR4")
    data = MockOptions().option_chain(underlying)
    return render_template("options/chain.html", underlying=underlying, chain=data)

@bp.route("/positions")
def positions():
    # carregar positions de opções (Position.is_option = True)
    return render_template("options/positions.html")
