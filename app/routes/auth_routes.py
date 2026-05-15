from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.schemas.usuario_schema import UsuarioCreate, UsuarioUpdate, UsuarioResponse
from app.schemas.auth_schema import LoginRequest, TokenResponse
from app.services.auth_service import AuthService
from app.core.jwt import verify_token
from app.repositories.user_repository import UserRepository
from app.repositories.rol_repository import RolRepository


security = HTTPBearer()


router = APIRouter(prefix="/auth", tags=["Auth"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_auth_service(db: Session = Depends(get_db)):
    return AuthService(db)


@router.post("/register", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def register(data: UsuarioCreate, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.register_user(
        pnombre=data.pnombre,
        snombre=data.snombre,
        papellido=data.papellido,
        sapellido=data.sapellido,
        email=data.email,
        telefono=data.telefono,
        password=data.password,
    )


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    request: Request,
    auth_service: AuthService = Depends(get_auth_service),
):
    ip = request.client.host if request.client else ""
    return auth_service.login(
        email=data.email,
        password=data.password,
        ip_origen=ip,
    )


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    payload = verify_token(credentials.credentials)
    user_id = int(payload.get("sub"))
    repo = UserRepository(db)
    user = repo.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario no encontrado")

    rol_repo = RolRepository(db)
    user.roles = rol_repo.get_user_roles(user_id)
    return user


def require_roles(required_roles: list[str]):
    def role_checker(current_user=Depends(get_current_user)):
        user_role_names = [r.nombre_rol for r in current_user.roles]
        if not any(r in user_role_names for r in required_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permisos para acceder a este recurso",
            )
        return current_user
    return role_checker


@router.get("/me", response_model=UsuarioResponse)
def me(current_user=Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UsuarioResponse)
def update_me(
    data: UsuarioUpdate,
    current_user=Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.update_user(current_user.user_id, data.model_dump())


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
def delete_me(
    current_user=Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service),
):
    auth_service.delete_user(current_user.user_id)


@router.get("/users", response_model=list[UsuarioResponse])
def list_users(
    auth_service: AuthService = Depends(get_auth_service),
    current_user=Depends(require_roles(["admin"])),
):
    return auth_service.get_all_users()


@router.get("/users/{user_id}", response_model=UsuarioResponse)
def get_user(
    user_id: int,
    auth_service: AuthService = Depends(get_auth_service),
    current_user=Depends(require_roles(["admin"])),
):
    return auth_service.get_user_by_id(user_id)


@router.put("/users/{user_id}", response_model=UsuarioResponse)
def update_user(
    user_id: int,
    data: UsuarioUpdate,
    auth_service: AuthService = Depends(get_auth_service),
    current_user=Depends(require_roles(["admin"])),
):
    return auth_service.update_user(user_id, data.model_dump())


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    auth_service: AuthService = Depends(get_auth_service),
    current_user=Depends(require_roles(["admin"])),
):
    auth_service.delete_user(user_id)
