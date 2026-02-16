from sqlalchemy import Column, BigInteger, ForeignKey, Integer, String, Enum, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class Nota(Base):
    __tablename__ = "nota"

    id_nota = Column(BigInteger, primary_key=True, index=True)
    id_estudiante = Column(BigInteger, ForeignKey("estudiante.id_usuario"), nullable=False)
    id_evaluacion = Column(BigInteger, ForeignKey("evaluacion.id_evaluacion"), nullable=False)
    valor = Column(Integer, nullable=False)
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    estudiante = relationship("Estudiante", back_populates="notas")
    evaluacion = relationship("Evaluacion", back_populates="notas")
    
