from uuid import uuid4

from sqlalchemy import CheckConstraint, Column, DateTime, Enum, Float, ForeignKey, Integer, String, UUID, func
from sqlalchemy.orm import relationship

from app.constants.enums import NivelDificultad, TipoRelacion
from app.db.session import Base


class Concepto(Base):
    """Modelo de concepto perteneciente a un temario."""

    __tablename__ = "conceptos"
    __table_args__ = (
        CheckConstraint("importancia >= 1 AND importancia <= 10", name="ck_conceptos_importancia"),
    )

    id = Column(UUID, primary_key=True, default=uuid4)
    temario_id = Column(UUID, ForeignKey("temarios.id"), nullable=False)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)
    dificultad = Column(Enum(NivelDificultad), nullable=False)
    estimado_horas = Column(Integer)
    importancia = Column(Integer, nullable=False, default=5)
    contenido_resumen = Column(String)
    orden_sugerido = Column(Integer)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    temario = relationship("Temario", back_populates="conceptos")
    ejercicios = relationship("Ejercicio", back_populates="concepto", cascade="all, delete-orphan")
    requisitos_salientes = relationship(
        "RelacionConcepto",
        foreign_keys="RelacionConcepto.origen_id",
        back_populates="origen_concepto",
        cascade="all, delete-orphan",
    )
    requisitos_entrantes = relationship(
        "RelacionConcepto",
        foreign_keys="RelacionConcepto.destino_id",
        back_populates="destino_concepto",
        cascade="all, delete-orphan",
    )


class RelacionConcepto(Base):
    """Arista de conocimiento entre conceptos (grafo de prerequisitos)."""

    __tablename__ = "relaciones_conceptos"
    __table_args__ = (
        CheckConstraint("peso >= 0.0 AND peso <= 1.0", name="ck_relaciones_conceptos_peso"),
    )

    id = Column(UUID, primary_key=True, default=uuid4)
    origen_id = Column(UUID, ForeignKey("conceptos.id"), nullable=False)
    destino_id = Column(UUID, ForeignKey("conceptos.id"), nullable=False)
    tipo = Column(Enum(TipoRelacion), nullable=False)
    peso = Column(Float, nullable=False, default=0.5)
    nota = Column(String)
    created_at = Column(DateTime, default=func.now())

    origen_concepto = relationship("Concepto", foreign_keys=[origen_id], back_populates="requisitos_salientes")
    destino_concepto = relationship("Concepto", foreign_keys=[destino_id], back_populates="requisitos_entrantes")
