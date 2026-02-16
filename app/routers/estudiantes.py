from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.estudiante import Estudiante
from app.schemas.estudiante import EstudianteCreate, EstudianteOut, EstudianteCreate
from app.schemas.usuario import UsuarioCreate, UsuarioOut, LoginResponse, LoginRequest
from app.models.usuario import Usuario
from app.models.curso import Curso

router = APIRouter(
    prefix="/estudiantes",
    tags=["Estudiantes"]
)

@router.post("/", response_model=EstudianteOut, status_code=status.HTTP_201_CREATED)
def crear_estudiante(usuario: EstudianteCreate, db: Session = Depends(get_db)):
    # Verificar si el usuario ya existe
    existente = db.query(Usuario).filter(Usuario.id_usuario == usuario.id_usuario).first()
    if existente and existente.rol == "estudiante":
        nuevo_estudiante = Estudiante(
            id_usuario=existente.id_usuario
        )
        db.add(nuevo_estudiante)
        db.commit()
        db.refresh(nuevo_estudiante)
        return nuevo_estudiante
    else:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El nombre de usuario no existe, primero debe crear el usuario"
        )

