from uuid import uuid4

from sqlalchemy import Column, DateTime, Integer, String, UUID, func
from sqlalchemy.orm import relationship

from app.db.session import Base


class Usuario(Base):
    """Modelo de usuario para autenticacion y preferencias de estudio."""

    __tablename__ = "usuarios"

    id = Column(UUID, primary_key=True, default=uuid4)
    email = Column(String, unique=True, index=True, nullable=False)
    nombre = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    horas_disponibles_diarias = Column(Integer, default=2)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    temarios = relationship("Temario", back_populates="usuario", cascade="all, delete-orphan")
    progresos = relationship("ProgresoUsuarioConcepto", back_populates="usuario", cascade="all, delete-orphan")
    respuestas = relationship("RespuestaUsuario", back_populates="usuario", cascade="all, delete-orphan")
