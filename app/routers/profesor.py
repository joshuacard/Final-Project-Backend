from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.profesor import ProfesorCreate, ProfesorOut
from app.models.usuario import Usuario
from app.models.profesor import Profesor

router = APIRouter(
    prefix="/profesores",
    tags=["Profesores"]
)

@router.post("/", response_model=ProfesorOut, status_code=status.HTTP_201_CREATED)
def crear_profesor(usuario: ProfesorCreate, db: Session = Depends(get_db)):
    # Verificar si el usuario ya existe
    existente = db.query(Usuario).filter(Usuario.id_usuario == usuario.id_usuario).first()
    if existente.rol == "profesor":
        nuevo_profesor = Profesor(
            id_usuario=existente.id_usuario,
            especialidad=usuario.especialidad
        )
        db.add(nuevo_profesor)
        db.commit()
        db.refresh(nuevo_profesor)
        return nuevo_profesor
    else:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El nombre de usuario no existe, o el usuario no tiene el rol de profesor, primero debe crear el usuario con rol profesor"
        )

