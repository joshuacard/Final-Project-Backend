from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.nota import Nota
from app.schemas.nota import NotaCreate, NotaOut, NotaUpdate
from app.models.estudiante import Estudiante
from app.models.evaluacion import Evaluacion



router = APIRouter(
    prefix="/notas",
    tags=["Notas"]
)

@router.post("/", response_model=NotaOut, status_code=status.HTTP_201_CREATED)
def crear_nota(nota: NotaCreate, db: Session = Depends(get_db)):
    # Verificar si la nota ya existe
    existente = db.query(Nota).filter(Nota.id_nota == nota.id_nota).first()
    estudiante = db.query(Estudiante).filter(Estudiante.id_usuario == nota.id_estudiante).first()
    evaluacion = db.query(Evaluacion).filter(Evaluacion.id_evaluacion == nota.id_evaluacion).first()
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Una nota con ese id ya existe"
        )
    elif nota.valor < 0 or nota.valor > 100:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El valor de la nota debe estar entre 0 y 100"
        )
    # Verificar si el estudiante existe
    elif not evaluacion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La evaluación con ese id no existe"
        )
    elif not estudiante:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El estudiante con ese id no existe"
        )
    nueva_nota = Nota(
        id_nota=nota.id_nota,
        id_estudiante=nota.id_estudiante,
        id_evaluacion=nota.id_evaluacion,
        valor=nota.valor
    )

    db.add(nueva_nota)
    db.commit()
    db.refresh(nueva_nota)
    return nueva_nota

@router.get("/", response_model=list[NotaOut])
def listar_notas(db: Session = Depends(get_db)):
    return db.query(Nota).all()

@router.get("/{id_nota}", response_model=NotaOut)
def obtener_nota(id_nota: int, db: Session = Depends(get_db)):
    nota = db.query(Nota).filter(Nota.id_nota == id_nota).first()
    if not nota:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La nota no existe"
        )
    return nota

@router.put("/{id_nota}", response_model=NotaOut)
def actualizar_nota(id_nota: int, datos: NotaUpdate, db: Session = Depends(get_db)):

    nota = db.get(Nota, id_nota)

    if not nota:
        raise HTTPException(
            status_code=404,
            detail="Nota no encontrada"
        )

    nota.valor = datos.valor

    db.commit()
    db.refresh(nota)

    return nota
