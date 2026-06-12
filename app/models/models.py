from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db import Base


class Partido(Base):
    """Modelo Partido: representa un partido de fútbol."""
    __tablename__ = "partidos"

    id = Column(Integer, primary_key=True)
    equipo_local = Column(String(100), nullable=False)
    equipo_visitante = Column(String(100), nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    estadio = Column(String(100), nullable=True)

    predicciones = relationship("Prediccion", back_populates="partido", cascade="all, delete-orphan")


class Prediccion(Base):
    """Modelo Prediccion: guarda predicciones realizadas por usuarios."""
    __tablename__ = "predicciones"

    id = Column(Integer, primary_key=True)
    partido_id = Column(Integer, ForeignKey("partidos.id"), nullable=False)
    ganador = Column(String(20), nullable=False)  # 'local', 'visitante', 'empate'
    goles_local = Column(Integer, nullable=False)
    goles_visitante = Column(Integer, nullable=False)

    partido = relationship("Partido", back_populates="predicciones")
