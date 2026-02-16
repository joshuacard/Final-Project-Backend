from pydantic import BaseModel, Field
from typing import Literal

class ClaseBase(BaseModel):
    id_clase: int = Field(..., gt=0)

class ClaseCreate(ClaseBase):
    nombre: str = Field(..., min_length=1, max_length=50)
    id_curso: int = Field(..., gt=0)
    id_profesor: int = Field(..., gt=0)

class ClaseOut(BaseModel):
    id_clase: int
    nombre: str
    id_curso: int
    id_profesor: int

    class Config:
        orm_mode = True

class ClaseUpdate(BaseModel):
    id_profesor: int = Field(..., gt=0)