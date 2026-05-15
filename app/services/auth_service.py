from datetime import date

from app.repositories.user_repository import UserRepository
from app.repositories.rol_repository import RolRepository
from app.repositories.session_login_repository import SessionLoginRepository
from app.core.security import (
    hash_password,
    verify_password
)
from app.models.usuario import Usuario
from app.core.jwt import create_access_token
from app.core.exceptions import BadRequestException, UnauthorizedException


class AuthService:

    def __init__(self, db):
        self.user_repository = UserRepository(db)
        self.rol_repository = RolRepository(db)
        self.session_login_repository = SessionLoginRepository(db)

    # =========================
    # REGISTER
    # =========================

    def register_user(
        self,
        pnombre,
        snombre,
        papellido,
        sapellido,
        email,
        telefono,
        password
    ):

        existing_user = (
            self.user_repository
            .get_user_by_email(email)
        )

        if existing_user:
            raise BadRequestException(
                "El usuario ya existe"
            )

        hashed_password = (
            hash_password(password)
        )

        new_user = Usuario(
            pnombre=pnombre,
            snombre=snombre,
            papellido=papellido,
            sapellido=sapellido,
            email=email,
            telefono=telefono,
            fecha_registro=date.today(),
            ultimo_login=date.today(),
            password=hashed_password
        )

        user = self.user_repository.create_user(new_user)

        usuario_role = self.rol_repository.get_or_create_role(
            "usuario", "Usuario regular", 1
        )
        self.rol_repository.assign_role_to_user(
            user.user_id, usuario_role.rol_id
        )

        return user

    # =========================
    # LOGIN
    # =========================

    def login(
        self,
        email,
        password,
        ip_origen=""
    ):

        user = (
            self.user_repository
            .get_user_by_email(email)
        )

        if not user:
            raise UnauthorizedException(
                "Usuario no encontrado"
            )

        valid_password = verify_password(
            password,
            user.password
        )

        if not valid_password:
            raise UnauthorizedException(
                "Password incorrecta"
            )

        self.user_repository.update_last_login(
            user,
            date.today()
        )

        self.session_login_repository.create_login_record(
            user.user_id, ip_origen
        )

        user_roles = self.rol_repository.get_user_roles(user.user_id)
        roles_data = [{"rol_id": r.rol_id, "nombre_rol": r.nombre_rol} for r in user_roles]

        token = create_access_token({
            "sub": str(user.user_id),
            "email": user.email,
            "roles": roles_data,
        })

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    # =========================
    # CRUD
    # =========================

    def get_all_users(self):
        return self.user_repository.get_all_users()

    def get_user_by_id(self, user_id: int):
        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            raise BadRequestException("Usuario no encontrado")
        return user

    def update_user(self, user_id: int, data: dict):
        user = self.get_user_by_id(user_id)
        for key, value in data.items():
            if value is not None:
                setattr(user, key, value)
        self.user_repository.db.commit()
        self.user_repository.db.refresh(user)
        return user

    def delete_user(self, user_id: int):
        user = self.get_user_by_id(user_id)
        self.user_repository.delete_user(user)