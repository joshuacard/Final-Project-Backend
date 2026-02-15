from fastapi import FastAPI
from app.models.usuario import Usuario
from fastapi import Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.routers import usuarios, estudiantes
from app.schemas.usuario import UsuarioCreate
from app.models import usuario, estudiante, curso

app = FastAPI(title="Sistema de Gestión Escolar")
app.include_router(usuarios.router)
app.include_router(estudiantes.router)
@app.get("/")
def root():
    return {"mensaje": "API del colegio funcionando correctamente"}
@app.get("/ping")
def ping():
    return {
        "status": "ok",
        "mensaje": "FastAPI y Uvicorn están funcionando"
    }
@app.get("/db-test")
def db_test(db: Session = Depends(get_db)):
    return {"mensaje": "Conexión a la base de datos exitosa"}
