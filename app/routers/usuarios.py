from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioOut, LoginResponse, LoginRequest
from app.models.usuario import Usuario

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    # Verificar si el usuario ya existe
    existente = db.query(Usuario).filter(Usuario.usuario == usuario.usuario).first()
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El nombre de usuario ya existe"
        )

    nuevo_usuario = Usuario(
        id_usuario=usuario.id_usuario,
        usuario=usuario.usuario,
        contrasena=usuario.contrasena,  # luego la hasheamos
        rol=usuario.rol
    )

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

@router.post("/login", response_model=LoginResponse)
def login(datos: LoginRequest, db: Session = Depends(get_db)):

    usuario_db = db.query(Usuario).filter(
        Usuario.usuario == datos.usuario
    ).first()

    if not usuario_db:
        raise HTTPException(
            status_code=401,
            detail="Credenciales inválidas"
        )

    if usuario_db.contrasena != datos.contrasena:
        raise HTTPException(
            status_code=401,
            detail="Credenciales inválidas"
        )

    return {"mensaje": "Autenticación satisfactoria"}