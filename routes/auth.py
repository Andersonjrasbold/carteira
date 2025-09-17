# routes/auth.py
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from sqlalchemy import func
from bd import db
from models.user import User

bp = Blueprint("auth", __name__, url_prefix="/auth")

# --------- LOGIN ---------
@bp.get("/login")
def login_form():
    return render_template("auth/login.html")

@bp.post("/login")
def login_submit():
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""

    if not email or not password:
        flash("Informe e-mail e senha.", "warning")
        return redirect(url_for("auth.login_form"))

    user = User.query.filter(func.lower(User.email) == email).first()
    if not user or not user.check_password(password):
        if user:
            user.failed_login_attempts = (user.failed_login_attempts or 0) + 1
            db.session.commit()
        flash("Credenciais inválidas.", "danger")
        return redirect(url_for("auth.login_form"))

    if not user.is_active:
        flash("Usuário desativado.", "warning")
        return redirect(url_for("auth.login_form"))

    session["user_id"] = user.id
    session["user"] = user.name or user.email
    user.failed_login_attempts = 0
    user.last_login_at = func.now()
    db.session.commit()

    flash("Bem-vindo!", "success")
    return redirect(url_for("dashboard.home"))

# --------- LOGOUT ---------
@bp.post("/logout")
def logout():
    session.clear()
    flash("Você saiu.", "info")
    return redirect(url_for("auth.login_form"))

# --------- REGISTER ---------
@bp.get("/register")
def register_form():
    return render_template("auth/register.html")

@bp.post("/register")
def register_submit():
    name = (request.form.get("name") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    phone = (request.form.get("phone") or "").strip()
    password = request.form.get("password") or ""
    confirm  = request.form.get("confirm") or ""

    if not name or not email or not password or not confirm:
        flash("Preencha nome, e-mail, senha e confirmação.", "warning")
        return redirect(url_for("auth.register_form"))
    if password != confirm:
        flash("As senhas não conferem.", "danger")
        return redirect(url_for("auth.register_form"))
    if len(password) < 6:
        flash("A senha deve ter pelo menos 6 caracteres.", "warning")
        return redirect(url_for("auth.register_form"))

    exists = User.query.filter(func.lower(User.email) == email).first()
    if exists:
        flash("Já existe um usuário com este e-mail.", "warning")
        return redirect(url_for("auth.register_form"))

    u = User(name=name, email=email, phone=phone, role="USER", is_active=True)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()

    flash("Conta criada com sucesso! Faça login.", "success")
    return redirect(url_for("auth.login_form"))
