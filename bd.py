# bd.py
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)

    # SECRET KEY
    app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev-secret-change-me")

    # DATABASE URL
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        # fallback local (opcional)
        db_path = os.path.join(app.instance_path, "carteira.db")
        db_url = f"sqlite:///{db_path}"

    app.config["SQLALCHEMY_DATABASE_URI"] = db_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Engine options úteis p/ RDS
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "pool_pre_ping": True,
        "pool_recycle": int(os.getenv("DB_POOL_RECYCLE", "900")),
        "pool_size": int(os.getenv("DB_POOL_SIZE", "5")),
        "max_overflow": int(os.getenv("DB_MAX_OVERFLOW", "5")),
        "pool_timeout": int(os.getenv("DB_POOL_TIMEOUT", "30")),
    }

    # Log SQL opcional (SQLALCHEMY_ECHO=1)
    echo = os.getenv("SQLALCHEMY_ECHO")
    if echo is not None:
        app.config["SQLALCHEMY_ECHO"] = echo.lower() in ("1", "true", "yes")

    # Aceitar /rota e /rota/
    app.url_map.strict_slashes = False

    db.init_app(app)

    # --- MODELS (importar ANTES do migrate) ---
    try:
        from models import CashEntry, Asset, Option, Broker, Trade, Position, Dividend, User  # << ADICIONADO
    except Exception:
        from models.cash import CashEntry
        Asset = Option = Broker = Trade = Position = Dividend = None

    migrate.init_app(app, db)

    # --- BLUEPRINTS ---
    from routes.dashboard import bp as dashboard_bp
    from routes.options import bp as options_bp
    from routes.dividends import bp as dividends_bp
    from routes.cashflow import bp as cashflow_bp
    from routes.auth import bp as auth_bp  # << ADICIONADO

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(options_bp)
    app.register_blueprint(dividends_bp)
    app.register_blueprint(cashflow_bp)
    app.register_blueprint(auth_bp)  # << ADICIONADO

    # `flask --app app.py shell` já com db e models
    @app.shell_context_processor
    def _ctx():
        ctx = {"db": db, "CashEntry": CashEntry}
        if Asset:      ctx["Asset"] = Asset
        if Option:     ctx["Option"] = Option
        if Broker:     ctx["Broker"] = Broker
        if Trade:      ctx["Trade"] = Trade
        if Position:   ctx["Position"] = Position
        if Dividend:   ctx["Dividend"] = Dividend
        if User:       ctx["User"] = User  # << ADICIONADO
        return ctx

    return app
