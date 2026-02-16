from pydantic import BaseModel, Field
from typing import Literal

class NotaBase(BaseModel):
    id_nota: int = Field(..., gt=0)
    id_estudiante: int = Field(..., gt=0)
    id_evaluacion: int = Field(..., gt=0)
    valor: float = Field(..., gt=0, lt=100)


class NotaCreate(NotaBase):
    pass


class NotaOut(BaseModel):
    id_nota: int
    id_estudiante: int
    id_evaluacion: int
    valor: float
    class Config:
        orm_mode = True

class NotaUpdate(BaseModel):
    valor: float = Field(..., gt=0, lt=100)