from uuid import uuid4

from sqlalchemy import Column, DateTime, Enum, Float, ForeignKey, Integer, UUID, UniqueConstraint, func
from sqlalchemy.orm import relationship

from app.constants.enums import EstadoProgreso
from app.db.session import Base


class ProgresoUsuarioConcepto(Base):
    """Progreso agregado de un usuario sobre un concepto."""

    __tablename__ = "progresos_usuarios_conceptos"
    __table_args__ = (
        UniqueConstraint("usuario_id", "concepto_id", name="uq_progreso_usuario_concepto"),
    )

    id = Column(UUID, primary_key=True, default=uuid4)
    usuario_id = Column(UUID, ForeignKey("usuarios.id"), nullable=False)
    concepto_id = Column(UUID, ForeignKey("conceptos.id"), nullable=False)
    estado = Column(Enum(EstadoProgreso), nullable=False)
    puntuacion_promedio = Column(Float)
    intentos_totales = Column(Integer, default=0)
    respuestas_correctas = Column(Integer, default=0)
    tiempo_total_segundos = Column(Integer, default=0)
    ultima_evaluacion = Column(DateTime)
    proxima_evaluacion_recomendada = Column(DateTime)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    usuario = relationship("Usuario", back_populates="progresos")
    concepto = relationship("Concepto")
