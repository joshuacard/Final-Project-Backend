from pydantic import BaseModel, Field
from typing import Literal


class EvaluacionBase(BaseModel):
    id_evaluacion: int = Field(..., gt=0)
    id_clase: int = Field(..., gt=0)
    nombre: str = Field(..., min_length=1, max_length=50)


class EvaluacionCreate(EvaluacionBase):
    porcentaje: int = Field(..., gt=0, lt=101)



class EvaluacionOut(EvaluacionBase):
    id_evaluacion: int
    nombre: str
    porcentaje: int
    class Config:
        orm_mode = True

class EvaluacionUpdate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=50)
    porcentaje: int = Field(..., gt=0, lt=101)