# bd.py
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv  # <— add

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    load_dotenv()  # <— carrega variáveis do .env

    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)

    # SECRET KEY (pega do ambiente ou gera uma temporária)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32)

    db_path = os.path.join(app.instance_path, "carteira.db")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from models.cash import CashEntry
    migrate.init_app(app, db)

    from routes.dashboard import bp as dashboard_bp
    from routes.options import bp as options_bp
    from routes.dividends import bp as dividends_bp
    from routes.cashflow import bp as cashflow_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(options_bp)
    app.register_blueprint(dividends_bp)
    app.register_blueprint(cashflow_bp)

    with app.app_context():
        db.create_all()

    @app.get("/")
    def index():
        return "Olá, Consolidador de Carteira!"

    return app
