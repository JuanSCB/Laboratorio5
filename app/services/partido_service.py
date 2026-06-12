import os
import requests
from typing import List
from datetime import datetime

from ..models.models import Partido
from ..repositories.partido_repository import PartidoRepository


class PartidoService:
    """Lógica de negocio para Partidos."""

    def __init__(self):
        self.repo = PartidoRepository()

    def load_matches_from_api(self):
        """
        Carga partidos desde una API pública o simulada.
        Si la API no está disponible, utiliza partidos simulados.
        """

        # Evitar duplicados
        if self.repo.exists():
            return []

        url = os.getenv("API_MATCHES_URL")
        matches = []

        if url:
            try:
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                matches = response.json()
            except Exception:
                matches = []

        if not matches:

            matches = [
                {
                    "equipo_local": "México",
                    "equipo_visitante": "Sudáfrica",
                    "fecha": "2026-06-11T20:00:00",
                    "estadio": "Estadio Azteca",
                },
                {
                    "equipo_local": "Canadá",
                    "equipo_visitante": "Bosnia y Herzegovina",
                    "fecha": "2026-06-12T15:00:00",
                    "estadio": "BMO Field",
                },
                {
                    "equipo_local": "Estados Unidos",
                    "equipo_visitante": "Paraguay",
                    "fecha": "2026-06-12T20:00:00",
                    "estadio": "SoFi Stadium",
                },
                {
                    "equipo_local": "Brasil",
                    "equipo_visitante": "Marruecos",
                    "fecha": "2026-06-15T18:00:00",
                    "estadio": "Hard Rock Stadium",
                },
                {
                    "equipo_local": "España",
                    "equipo_visitante": "Uruguay",
                    "fecha": "2026-06-16T20:00:00",
                    "estadio": "SoFi Stadium",
                },
                {
                    "equipo_local": "Francia",
                    "equipo_visitante": "Senegal",
                    "fecha": "2026-06-17T19:00:00",
                    "estadio": "AT&T Stadium",
                },
                {
                    "equipo_local": "Argentina",
                    "equipo_visitante": "Argelia",
                    "fecha": "2026-06-18T20:00:00",
                    "estadio": "MetLife Stadium",
                },
                {
                    "equipo_local": "Inglaterra",
                    "equipo_visitante": "Dinamarca",
                    "fecha": "2026-06-19T18:00:00",
                    "estadio": "Gillette Stadium",
                },
                {
                    "equipo_local": "Portugal",
                    "equipo_visitante": "Japón",
                    "fecha": "2026-06-20T20:00:00",
                    "estadio": "AT&T Stadium",
                },
                {
                    "equipo_local": "Alemania",
                    "equipo_visitante": "Corea del Sur",
                    "fecha": "2026-06-21T18:00:00",
                    "estadio": "Lumen Field",
                },
                {
                    "equipo_local": "Italia",
                    "equipo_visitante": "Bélgica",
                    "fecha": "2026-06-22T20:00:00",
                    "estadio": "BMO Field",
                },
                {
                    "equipo_local": "Países Bajos",
                    "equipo_visitante": "Croacia",
                    "fecha": "2026-06-23T18:00:00",
                    "estadio": "Mercedes-Benz Stadium",
                },
            ]

        created = []

        for match in matches:

            partido = Partido(
                equipo_local=match["equipo_local"],
                equipo_visitante=match["equipo_visitante"],
                fecha=datetime.fromisoformat(match["fecha"]),
                estadio=match["estadio"],
            )

            created.append(self.repo.add(partido))

        return created

    def list_partidos(self) -> List[Partido]:
        return self.repo.get_all()

    def get_partido(self, partido_id: int) -> Partido:
        return self.repo.get_by_id(partido_id)