from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.models.evaluacion import Evaluacion
from app.models.estudiante import Estudiante
from app.schemas.evaluacion import EvaluacionCreate, EvaluacionOut
from app.models.clase import Clase


router = APIRouter(
    prefix="/evaluaciones",
    tags=["Evaluaciones"]
)

@router.post("/", response_model=EvaluacionOut, status_code=status.HTTP_201_CREATED)
def crear_evaluacion(evaluacion: EvaluacionCreate, db: Session = Depends(get_db)):
    # Verificar si el curso existe
    curso_db = db.query(Clase).filter(Clase.id_clase == evaluacion.id_clase).first()
    if curso_db:
        nueva_evaluacion = Evaluacion(
            id_clase=evaluacion.id_clase,
            nombre=evaluacion.nombre,
            porcentaje=evaluacion.porcentaje
        )
        db.add(nueva_evaluacion)
        db.commit()
        db.refresh(nueva_evaluacion)
        return nueva_evaluacion
    else:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="La clase no existe, primero debe crear la clase"
        )
