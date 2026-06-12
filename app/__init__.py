import os
from flask import Flask
from .db import init_db

def create_app():

    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static"
    )

    app.config.from_mapping(
        SECRET_KEY=os.getenv("SECRET_KEY", "dev"),
        DATABASE_URL=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg2://postgres:postgres@db:5432/predicciones_db"
        ),
    )

    init_db(app.config["DATABASE_URL"])

    from .routes.routes import main_bp
    app.register_blueprint(main_bp)

    from .services.partido_service import PartidoService

    try:
        PartidoService().load_matches_from_api()
    except Exception as e:
        print("Error cargando partidos:", e)

    return app