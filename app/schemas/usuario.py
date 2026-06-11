from pydantic import BaseModel, Field
from typing import Literal

class UsuarioBase(BaseModel):
    usuario: str = Field(..., min_length=4, max_length=80)
    rol: Literal["estudiante", "profesor", "administrativo"]

class UsuarioCreate(UsuarioBase):
    id_usuario: int = Field(..., gt=0)
    contrasena: str = Field(..., min_length=8, max_length=128)

class UsuarioLogin(BaseModel):
    usuario: str
    contrasena: str
    
class UsuarioOut(BaseModel):
    id_usuario: int
    usuario: str
    rol: str
    estado: str
    class Config:
        orm_mode = True

class LoginRequest(BaseModel):
    usuario: str
    contrasena: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    id_usuario: int
    usuario: str
    rol: str

class UsuarioUpdateState(BaseModel):
    estado: Literal["activo", "inactivo"] = Field(..., description="Estado del usuario, puede ser 'activo' o 'inactivo'")

class UsuarioUpdatePassword(BaseModel):
    contrasena: str = Field(..., min_length=8, max_length=128)