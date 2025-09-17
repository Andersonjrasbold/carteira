# routes/cashflow.py
from datetime import date, datetime, timedelta
from collections import defaultdict
from decimal import Decimal

from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import extract  # << usar extract em vez de strftime

from bd import db
from models.cash import CashEntry, parse_brl_to_decimal, add_months

bp = Blueprint("cashflow", __name__, url_prefix="/cashflow")


@bp.get("/")
def index():
    """Lista lançamentos do ano selecionado (ou ano atual) + resumo mensal."""
    try:
        year = int(request.args.get("year") or date.today().year)
    except ValueError:
        year = date.today().year

    month = request.args.get("month")  # opcional (1-12)
    month_int = int(month) if month and month.isdigit() else None

    # ------ LISTA ------
    if month_int:
        q = (CashEntry.query
             .filter(extract("year", CashEntry.date) == year,
                     extract("month", CashEntry.date) == month_int))
    else:
        q = CashEntry.query.filter(extract("year", CashEntry.date) == year)

    entries = q.order_by(CashEntry.date.desc(), CashEntry.id.desc()).all()

    # ------ RESUMO DO ANO ------
    all_year = CashEntry.query.filter(extract("year", CashEntry.date) == year).all()
    summary = {m: {"in": Decimal("0"), "out": Decimal("0"), "saldo": Decimal("0")} for m in range(1, 13)}
    for e in all_year:
        m = e.date.month
        if e.kind == "IN":
            summary[m]["in"] += e.amount
        else:
            summary[m]["out"] += e.amount
        summary[m]["saldo"] = summary[m]["in"] - summary[m]["out"]

    # ------ TOTAIS DA LISTA ------
    total_in = sum((e.amount for e in entries if e.kind == "IN"), Decimal("0"))
    total_out = sum((e.amount for e in entries if e.kind == "OUT"), Decimal("0"))
    saldo = total_in - total_out

    return render_template(
        "cashflow/index.html",
        entries=entries,
        year=year,
        month=month_int,
        summary=summary,
        total_in=total_in,
        total_out=total_out,
        saldo=saldo,
    )


@bp.post("/entry")
def create_entry():
    """Cria lançamento e, se marcado, gera recorrência mensal por N meses."""
    f = request.form
    kind = f.get("kind") or "IN"  # IN ou OUT
    description = f.get("description") or ""
    category = f.get("category") or ""
    notes = f.get("notes") or ""
    amount = parse_brl_to_decimal(f.get("amount"))
    date_str = f.get("date")  # yyyy-mm-dd
    try:
        d = datetime.strptime(date_str, "%Y-%m-%d").date()
    except Exception:
        d = date.today()

    # recorrência
    recur = f.get("recurrence") == "on"
    count = int(f.get("recurrence_count") or "1")
    count = max(1, min(count, 36))  # limita a 36 meses por segurança

    # cria o primeiro + recorrências
    for i in range(count):
        di = add_months(d, i)
        e = CashEntry(kind=kind, description=description, category=category, date=di, amount=amount, notes=notes)
        db.session.add(e)

    db.session.commit()
    flash("Lançamento criado com sucesso.", "success")
    return redirect(url_for("cashflow.index", year=d.year, month=d.month))


@bp.post("/entry/<int:entry_id>/update")
def update_entry(entry_id):
    e = CashEntry.query.get_or_404(entry_id)
    f = request.form
    e.kind = f.get("kind") or e.kind
    e.description = f.get("description") or e.description
    e.category = f.get("category") or e.category
    e.notes = f.get("notes") or e.notes
    e.amount = parse_brl_to_decimal(f.get("amount"))
    try:
        e.date = datetime.strptime(f.get("date"), "%Y-%m-%d").date()
    except Exception:
        pass
    db.session.commit()
    flash("Lançamento atualizado.", "success")
    return redirect(url_for("cashflow.index", year=e.date.year, month=e.date.month))


@bp.post("/entry/<int:entry_id>/delete")
def delete_entry(entry_id):
    e = CashEntry.query.get_or_404(entry_id)
    yr, mo = e.date.year, e.date.month
    db.session.delete(e)
    db.session.commit()
    flash("Lançamento removido.", "info")
    return redirect(url_for("cashflow.index", year=yr, month=mo))
