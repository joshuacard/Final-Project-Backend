from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.clase import ClaseCreate, ClaseOut, ClaseUpdate
from app.models.clase import Clase


router = APIRouter(
    prefix="/clases",
    tags=["Clases"]
)

@router.post("/", response_model=ClaseOut, status_code=status.HTTP_201_CREATED)
def crear_clase(clase: ClaseCreate, db: Session = Depends(get_db)):
    # Verificar si la clase ya existe
    existente = db.query(Clase).filter(Clase.nombre == clase.nombre and Clase.id_curso == clase.id_curso).first()
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Una clase con ese nombre ya existe en ese curso"
        )
    nueva_clase = Clase(
        id_clase=clase.id_clase,
        nombre=clase.nombre,
        id_curso=clase.id_curso,
        id_profesor=clase.id_profesor
    )

    db.add(nueva_clase)
    db.commit()
    db.refresh(nueva_clase)
    return nueva_clase

@router.get("/", response_model=list[ClaseOut])
def listar_clases(db: Session = Depends(get_db)):
    return db.query(Clase).all()

@router.get("/{id_clase}", response_model=ClaseOut)
def obtener_clase(id_clase: int, db: Session = Depends(get_db)):
    clase_db = db.query(Clase).filter(Clase.id_clase == id_clase).first()
    if not clase_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La clase no existe"
        )
    return clase_db

@router.put("/{id_clase}", response_model=ClaseOut)
def actualizar_clase(id_clase: int, clase: ClaseUpdate, db: Session = Depends(get_db)):
    clase_db = db.query(Clase).filter(Clase.id_clase == id_clase).first()
    if not clase_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La clase no existe"
        )
    clase_db.id_profesor = clase.id_profesor
    db.commit()
    db.refresh(clase_db)
    return clase_db