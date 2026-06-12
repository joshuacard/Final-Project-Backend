from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dependencies import get_db
from app.auth import create_access_token, get_current_user, get_password_hash, verify_password
from app.schemas.usuario import UsuarioCreate, UsuarioOut, LoginResponse, LoginRequest, UsuarioUpdatePassword, UsuarioUpdateState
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

    try:
        password_hash = get_password_hash(usuario.contrasena)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc)
        ) from exc

    nuevo_usuario = Usuario(
        id_usuario=usuario.id_usuario,
        usuario=usuario.usuario,
        contrasena=password_hash,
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

    if not usuario_db or not verify_password(datos.contrasena, usuario_db.contrasena):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas"
        )

    access_token = create_access_token(
        data={
            "sub": str(usuario_db.id_usuario),
            "rol": usuario_db.rol,
            "usuario": usuario_db.usuario,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "id_usuario": usuario_db.id_usuario,
        "usuario": usuario_db.usuario,
        "rol": usuario_db.rol,
    }

@router.get("/", response_model=list[UsuarioOut])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(Usuario).all()

@router.get("/me", response_model=UsuarioOut)
def read_current_user(current_user: Usuario = Depends(get_current_user)):
    return current_user

@router.get("/{id_usuario}", response_model=UsuarioOut)
def obtener_usuario(id_usuario: int, db: Session = Depends(get_db)):
    usuario_db = db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
    if not usuario_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe"
        )
    return usuario_db

@router.put("/{id_usuario}/estado", response_model=UsuarioOut)
def actualizar_estado_usuario(id_usuario: int, estado: UsuarioUpdateState, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    usuario_db = db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
    if not usuario_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe"
        )
    usuario_db.estado = estado.estado
    db.commit()
    db.refresh(usuario_db)
    return usuario_db

@router.put("/{id_usuario}/contrasena", response_model=UsuarioOut)
def actualizar_contrasena_usuario(id_usuario: int, contrasena: UsuarioUpdatePassword, db: Session = Depends(get_db), current_user: Usuario = Depends(get_current_user)):
    usuario_db = db.query(Usuario).filter(Usuario.id_usuario == id_usuario).first()
    if not usuario_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe"
        )
    try:
        usuario_db.contrasena = get_password_hash(contrasena.contrasena)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc)
        ) from exc
    db.commit()
    db.refresh(usuario_db)
    return usuario_db