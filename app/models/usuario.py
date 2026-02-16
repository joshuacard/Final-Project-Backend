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
    estudiante = relationship("Estudiante", back_populates="usuario", uselist=False) # Relación uno a uno con Estudiante, la relación debe marcarse en estudiante también.
    profesor = relationship("Profesor", back_populates="usuario", uselist=False) # Relación uno a uno con Profesor, equivalente a hacer JOIN entre Usuario y Profesor, pero sin necesidad de hacer un JOIN explícito en las consultas. Permite acceder a los datos del profesor directamente desde el usuario.