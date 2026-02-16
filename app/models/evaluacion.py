from sqlalchemy import Column, BigInteger, ForeignKey, Integer, String, Enum, DateTime
from datetime import datetime
from sqlalchemy.orm import relationship
from app.database import Base

class Evaluacion(Base):
    __tablename__ = "evaluacion"

    id_evaluacion = Column(BigInteger, primary_key=True, index=True)
    id_clase = Column(BigInteger, ForeignKey("clase.id_clase"), nullable=False)
    nombre = Column(String(50), nullable=False)
    porcentaje = Column(Integer, nullable=False)
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    clase = relationship("Clase", back_populates="evaluaciones")
    notas = relationship("Nota", back_populates="evaluacion")