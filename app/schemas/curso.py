from pydantic import BaseModel, Field
from typing import Literal

from app.schemas.usuario import UsuarioBase

class CursoBase(BaseModel):
    id_curso: int = Field(..., gt=0)

class CursoCreate(CursoBase):
    nombre: str = Field(..., min_length=1, max_length=50)
    anio: int = Field(..., gt=1900, lt=2100)
    estado: Literal["activo", "cerrado"] = "activo"


class CursoOut(BaseModel):
    id_curso: int
    nombre: str
    anio: int
    estado: str
    class Config:
        orm_mode = True


class CursoUpdate(BaseModel):
    estado: Literal["activo", "cerrado"] = Field(..., description="Estado del curso, puede ser 'activo' o 'cerrado'")