from uuid import uuid4

from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, UUID, func
from sqlalchemy.orm import relationship

from app.db.session import Base


class Temario(Base):
    """Modelo de temario vinculado a un usuario."""

    __tablename__ = "temarios"

    id = Column(UUID, primary_key=True, default=uuid4)
    usuario_id = Column(UUID, ForeignKey("usuarios.id"), nullable=False)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)
    numero_conceptos = Column(Integer, default=0)
    fecha_inicio = Column(Date, default=func.current_date())
    fecha_examen_estimado = Column(Date)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    usuario = relationship("Usuario", back_populates="temarios")
    conceptos = relationship("Concepto", back_populates="temario", cascade="all, delete-orphan")
