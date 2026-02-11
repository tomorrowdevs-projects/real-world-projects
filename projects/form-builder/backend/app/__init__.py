import os
from flask import Flask
from dotenv import load_dotenv
from flasgger import Swagger

from .extensions import db, migrate
from .routes import register_routes


def create_app():
    load_dotenv()

    app = Flask(__name__)

    # Configurações diretas após carregar o .env
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("SQLALCHEMY_DATABASE_URI")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    Swagger(app)

    db.init_app(app)
    migrate.init_app(app, db)

    register_routes(app)

    return app
