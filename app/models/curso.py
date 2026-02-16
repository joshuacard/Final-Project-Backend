from sqlalchemy import Column, BigInteger, ForeignKey, Integer, String, Enum, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Curso(Base):
    __tablename__ = "curso"

    id_curso = Column(BigInteger, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    anio = Column(Integer, nullable=False)
    estado = Column(Enum("activo", "cerrado"), name="estado", default="activo", nullable=False)
    estudiantes = relationship("Estudiante", back_populates="curso")
    clases = relationship("Clase", back_populates="curso")