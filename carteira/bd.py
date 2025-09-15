# bd.py
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask import Flask
from config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from routes.dashboard import bp as dashboard_bp
    from routes.options import bp as options_bp
    from routes.dividends import bp as dividends_bp
    from routes.assets import bp as assets_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(options_bp, url_prefix="/options")
    app.register_blueprint(dividends_bp, url_prefix="/dividends")
    app.register_blueprint(assets_bp, url_prefix="/assets")

    return app
