from typing import List, Optional
from ..db import SessionLocal
from ..models.models import Prediccion


class PrediccionRepository:
    """Repository para acceder a la tabla `predicciones`."""

    def __init__(self):
        if SessionLocal is None:
            raise RuntimeError("SessionLocal no inicializado. Llama init_db() antes de usar repositorios.")
        self.session = SessionLocal()

    def add(self, pred: Prediccion) -> Prediccion:
        self.session.add(pred)
        self.session.commit()
        self.session.refresh(pred)
        return pred

    def get_all(self) -> List[Prediccion]:
        return self.session.query(Prediccion).order_by(Prediccion.id.desc()).all()

    def get_by_partido(self, partido_id: int) -> List[Prediccion]:
        return self.session.query(Prediccion).filter(Prediccion.partido_id == partido_id).all()
