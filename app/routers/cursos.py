from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.curso import CursoCreate, CursoOut, CursoUpdate
from app.models.curso import Curso


router = APIRouter(
    prefix="/cursos",
    tags=["Cursos"]
)

@router.post("/", response_model=CursoOut, status_code=status.HTTP_201_CREATED)
def crear_curso(curso: CursoCreate, db: Session = Depends(get_db)):
    # Verificar si el curso ya existe
    existente = db.query(Curso).filter(Curso.nombre == curso.nombre).first()
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Un curso con ese nombre ya existe"
        )

    nuevo_curso = Curso(
        id_curso=curso.id_curso,
        nombre=curso.nombre,
        anio=curso.anio,
        estado=curso.estado
    )

    db.add(nuevo_curso)
    db.commit()
    db.refresh(nuevo_curso)
    return nuevo_curso

@router.get("/", response_model=list[CursoOut])
def listar_cursos(db: Session = Depends(get_db)):
    return db.query(Curso).all()

@router.get("/{id_curso}", response_model=CursoOut)
def obtener_curso(id_curso: int, db: Session = Depends(get_db)):
    curso_db = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    if not curso_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El curso no existe"
        )
    return curso_db

@router.put("/{id_curso}", response_model=CursoOut)
def actualizar_curso(id_curso: int, curso: CursoUpdate, db: Session = Depends(get_db)):
    curso_db = db.query(Curso).filter(Curso.id_curso == id_curso).first()
    if not curso_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El curso no existe"
        )
    curso_db.estado = curso.estado
    db.commit()
    db.refresh(curso_db)
    return curso_db

