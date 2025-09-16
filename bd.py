# bd.py (trecho relevante)
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)

    db_path = os.path.join(app.instance_path, "carteira.db")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # import e registro dos blueprints
    from routes.dashboard import bp as dashboard_bp
    from routes.options import bp as options_bp
    from routes.dividends import bp as dividends_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(options_bp)
    app.register_blueprint(dividends_bp)

    @app.get("/")
    def index():
        return "Olá, Consolidador de Carteira!"

    # DEV ONLY: cria tabelas se usar models
    # with app.app_context():
    #     db.create_all()

    return app
