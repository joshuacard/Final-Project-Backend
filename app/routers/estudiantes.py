from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.estudiante import Estudiante
from app.schemas.estudiante import EstudianteCreate, EstudianteOut, EstudianteCreate, EstudianteUpdate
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

@router.get("/", response_model=list[EstudianteOut])
def listar_estudiantes(db: Session = Depends(get_db)):
    return db.query(Estudiante).all()

@router.get("/{id_usuario}", response_model=EstudianteOut)
def obtener_estudiante(id_usuario: int, db: Session = Depends(get_db)):
    estudiante_db = db.query(Estudiante).filter(Estudiante.id_usuario == id_usuario).first()
    if not estudiante_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El estudiante no existe"
        )
    return estudiante_db

@router.put("/{id_usuario}", response_model=EstudianteOut)
def actualizar_estudiante(id_usuario: int, estudiante: EstudianteUpdate, db: Session = Depends(get_db)):
    estudiante_db = db.query(Estudiante).filter(Estudiante.id_usuario == id_usuario).first()
    if not estudiante_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El estudiante no existe"
        )
    curso_db = db.query(Curso).filter(Curso.id_curso == estudiante.id_curso).first()
    if not curso_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El curso no existe"
        )
    estudiante_db.id_curso = estudiante.id_curso
    db.commit()
    db.refresh(estudiante_db)
    return estudiante_db