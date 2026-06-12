from typing import List
from ..models.models import Prediccion
from ..repositories.prediccion_repository import PrediccionRepository
from ..repositories.partido_repository import PartidoRepository


class PrediccionService:
    """Lógica de negocio para Predicciones."""

    VALID_WINNERS = {"local", "visitante", "empate"}

    def __init__(self):
        self.repo = PrediccionRepository()
        self.part_repo = PartidoRepository()

    def validate_prediccion(self, pred: Prediccion) -> None:
        """Valida reglas de negocio para una predicción."""
        partido = self.part_repo.get_by_id(pred.partido_id)
        if not partido:
            raise ValueError("Partido no existe")

        if pred.ganador not in self.VALID_WINNERS:
            raise ValueError("Ganador inválido")

        if pred.goles_local < 0 or pred.goles_visitante < 0:
            raise ValueError("Los goles no pueden ser negativos")

    def register(self, partido_id: int, ganador: str, goles_local: int, goles_visitante: int) -> Prediccion:
        pred = Prediccion(
            partido_id=partido_id,
            ganador=ganador,
            goles_local=goles_local,
            goles_visitante=goles_visitante,
        )
        self.validate_prediccion(pred)
        return self.repo.add(pred)

    def list_predicciones(self) -> List[Prediccion]:
        return self.repo.get_all()
