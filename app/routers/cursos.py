from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.curso import CursoCreate, CursoOut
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

