import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base

Base = declarative_base()
SessionLocal = None


def init_db(database_url):
    global SessionLocal

    for intento in range(10):
        try:
            engine = create_engine(database_url)

            SessionLocal = scoped_session(
                sessionmaker(bind=engine)
            )

            # Importar los modelos antes de crear las tablas para que se registren
            from .models import models  # noqa: F401

            Base.metadata.create_all(bind=engine)

            print("Base de datos conectada")
            return

        except Exception as e:
            print(f"Esperando PostgreSQL... {e}")
            time.sleep(5)

    raise Exception("No se pudo conectar a PostgreSQL")