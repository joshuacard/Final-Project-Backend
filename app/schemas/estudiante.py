from pydantic import BaseModel, Field
from typing import Literal

from app.schemas.usuario import UsuarioBase

class EstudianteBase(BaseModel):
    id_usuario: int = Field(..., gt=0)

class EstudianteCreate(EstudianteBase):
    pass


class EstudianteOut(BaseModel):
    id_usuario: int
    id_curso: int | None
    class Config:
        orm_mode = True

class EstudianteUpdate(BaseModel):
    id_curso: int = Field(..., gt=0)