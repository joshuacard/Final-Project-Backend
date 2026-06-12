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

@router.get("/", response_model=list[ProfesorOut])
def listar_profesores(db: Session = Depends(get_db)):
    return db.query(Profesor).all()

@router.get("/{id_usuario}", response_model=ProfesorOut)
def obtener_profesor(id_usuario: int, db: Session = Depends(get_db)):
    profesor_db = db.query(Profesor).filter(Profesor.id_usuario == id_usuario).first()
    if not profesor_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El profesor no existe"
        )
    return profesor_db

