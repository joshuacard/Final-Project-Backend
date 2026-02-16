from sqlalchemy import Column, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Estudiante(Base):
    __tablename__ = "estudiante"

    id_usuario = Column(BigInteger, ForeignKey("usuario.id_usuario"), primary_key=True)
    usuario = relationship("Usuario", back_populates="estudiante")
    id_curso = Column(BigInteger, ForeignKey("curso.id_curso"), nullable=True)
    curso = relationship("Curso", back_populates="estudiantes")
    notas = relationship("Nota", back_populates="estudiante")