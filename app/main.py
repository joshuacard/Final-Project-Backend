from fastapi import FastAPI
from app.models.usuario import Usuario
from fastapi import Depends
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.routers import cursos, evaluaciones, profesor, usuarios, estudiantes, clases, notas


#link para swagger: http://localhost:8000/docs

app = FastAPI(title="Sistema de Gestión Escolar")
app.include_router(usuarios.router)
app.include_router(estudiantes.router)
app.include_router(cursos.router)
app.include_router(profesor.router)
app.include_router(clases.router)
app.include_router(evaluaciones.router)
app.include_router(notas.router)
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
