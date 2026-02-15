from sqlalchemy import Column, BigInteger, String, Enum, DateTime
from app.database import Base
from datetime import datetime
from sqlalchemy.orm import relationship

class Usuario(Base):
    __tablename__ = "usuario"

    id_usuario = Column(BigInteger, primary_key=True, index=True)
    usuario = Column(String(80), unique=True, nullable=False)
    contrasena = Column(String(255), nullable=False)
    rol = Column(Enum("estudiante", "profesor", "administrativo"), nullable=False)
    estado = Column(Enum("activo", "inactivo"), default="activo")
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    estudiante = relationship("Estudiante", back_populates="usuario", uselist=False)