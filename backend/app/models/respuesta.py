from uuid import uuid4

from sqlalchemy import JSON, CheckConstraint, Column, DateTime, Float, ForeignKey, Integer, String, Text, UUID, func
from sqlalchemy.orm import relationship

from app.db.session import Base


class RespuestaUsuario(Base):
    """Intento de respuesta de un usuario para un ejercicio."""

    __tablename__ = "respuestas_usuarios"
    __table_args__ = (
        CheckConstraint("puntuacion >= 0.0 AND puntuacion <= 1.0", name="ck_respuestas_usuarios_puntuacion"),
    )

    id = Column(UUID, primary_key=True, default=uuid4)
    usuario_id = Column(UUID, ForeignKey("usuarios.id"), nullable=False)
    ejercicio_id = Column(UUID, ForeignKey("ejercicios.id"), nullable=False)
    respuesta_texto = Column(Text)
    puntuacion = Column(Float)
    detalles_evaluacion = Column(JSON)
    feedback = Column(String)
    tiempo_resolucion = Column(Integer)
    numero_intento = Column(Integer, default=1)
    created_at = Column(DateTime, default=func.now())

    usuario = relationship("Usuario", back_populates="respuestas")
    ejercicio = relationship("Ejercicio", back_populates="respuestas")
