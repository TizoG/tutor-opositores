from uuid import uuid4

from sqlalchemy import JSON, Column, DateTime, Enum, Float, ForeignKey, Integer, String, Text, UUID, func
from sqlalchemy.orm import relationship

from app.constants.enums import NivelDificultad, TipoEjercicio
from app.db.session import Base


class Ejercicio(Base):
    """Modelo de ejercicios asociados a un concepto."""

    __tablename__ = "ejercicios"

    id = Column(UUID, primary_key=True, default=uuid4)
    concepto_id = Column(UUID, ForeignKey("conceptos.id"), nullable=False)
    tipo = Column(Enum(TipoEjercicio), nullable=False)
    enunciado = Column(Text, nullable=False)
    dificultad = Column(Enum(NivelDificultad), nullable=False)
    # En SQLite usamos JSON; al migrar a PostgreSQL, cambiar estos campos a JSONB.
    opciones = Column(JSON)
    respuesta_correcta = Column(Integer)
    criterios_evaluacion = Column(JSON, default=list)
    fuente = Column(String)
    veces_utilizado = Column(Integer, default=0)
    puntuacion_promedio = Column(Float)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    concepto = relationship("Concepto", back_populates="ejercicios")
    respuestas = relationship("RespuestaUsuario", back_populates="ejercicio", cascade="all, delete-orphan")
