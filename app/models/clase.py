from sqlalchemy import Column, BigInteger, ForeignKey, Integer, String, Enum, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Clase(Base):
    __tablename__ = "clase"

    id_clase = Column(BigInteger, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    id_curso = Column(Integer, ForeignKey("curso.id_curso"), nullable=False)
    id_profesor = Column(Integer,ForeignKey("profesor.id_usuario"), nullable=False)
    curso = relationship("Curso", back_populates="clases")
    profesor = relationship("Profesor", back_populates="clase", uselist=False)
    evaluaciones = relationship("Evaluacion", back_populates="clase")