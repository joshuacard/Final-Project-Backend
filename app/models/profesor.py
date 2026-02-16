from sqlalchemy import Column, BigInteger, ForeignKey, String, Enum, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Profesor(Base):
    __tablename__ = "profesor"

    id_usuario = Column(BigInteger, ForeignKey("usuario.id_usuario"), primary_key=True)
    usuario = relationship("Usuario", back_populates="profesor", uselist=False)
    especialidad = Column(String(100), nullable=True)
    clase = relationship("Clase", back_populates="profesor", uselist=False)