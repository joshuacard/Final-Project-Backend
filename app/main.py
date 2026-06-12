from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.dependencies import get_db
from app.routers import cursos, evaluaciones, profesor, usuarios, estudiantes, clases, notas


#link para swagger: http://localhost:8000/docs

app = FastAPI(title="Sistema de Gestión Escolar")

origins = [
    "http://localhost",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router)
app.include_router(estudiantes.router)#, dependencies=[Depends(get_current_user)])
app.include_router(cursos.router)#, dependencies=[Depends(get_current_user)])
app.include_router(profesor.router)#, dependencies=[Depends(get_current_user)])
app.include_router(clases.router)#, dependencies=[Depends(get_current_user)])
app.include_router(evaluaciones.router)#, dependencies=[Depends(get_current_user)])
app.include_router(notas.router)#, dependencies=[Depends(get_current_user)])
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
