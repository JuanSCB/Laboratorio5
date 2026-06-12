from typing import List, Optional
from ..db import SessionLocal
from ..models.models import Partido


class PartidoRepository:
    """Repository para acceder a la tabla `partidos`."""

    def __init__(self):
        if SessionLocal is None:
            raise RuntimeError("SessionLocal no inicializado. Llama init_db() antes de usar repositorios.")
        self.session = SessionLocal()

    def add(self, partido: Partido) -> Partido:
        self.session.add(partido)
        self.session.commit()
        self.session.refresh(partido)
        return partido

    def get_all(self) -> List[Partido]:
        return self.session.query(Partido).order_by(Partido.fecha).all()

    def get_by_id(self, partido_id: int) -> Optional[Partido]:
        return self.session.query(Partido).filter(Partido.id == partido_id).one_or_none()

    def exists(self) -> bool:
        return self.session.query(Partido).first() is not None
