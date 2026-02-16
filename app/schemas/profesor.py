from pydantic import BaseModel, Field
from typing import Literal

from app.schemas.usuario import UsuarioBase

class ProfesorBase(BaseModel):
    id_usuario: int = Field(..., gt=0)

class ProfesorCreate(ProfesorBase):
    especialidad: str = Field(..., min_length=1, max_length=100)


class ProfesorOut(BaseModel):
    id_usuario: int
    especialidad: str | None
    class Config:
        orm_mode = True
