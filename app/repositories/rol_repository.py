from datetime import date
from typing import Optional

from sqlalchemy.exc import SQLAlchemyError

from app.models.rol import Rol
from app.models.usuario_rol import UsuarioRol


class RolRepository:

    def __init__(self, db):
        self.db = db

    def get_role_by_name(self, nombre_rol: str) -> Optional[Rol]:
        return self.db.query(Rol).filter(
            Rol.nombre_rol == nombre_rol
        ).first()

    def get_or_create_role(self, nombre_rol: str, descripcion: str = "", nivel_acceso: int = 1) -> Rol:
        role = self.get_role_by_name(nombre_rol)
        if not role:
            try:
                role = Rol(
                    nombre_rol=nombre_rol,
                    descripcion=descripcion,
                    nivel_acceso=nivel_acceso,
                )
                self.db.add(role)
                self.db.commit()
                self.db.refresh(role)
            except SQLAlchemyError:
                self.db.rollback()
                raise
        return role

    def assign_role_to_user(self, user_id: int, rol_id: int) -> UsuarioRol:
        existing = self.db.query(UsuarioRol).filter(
            UsuarioRol.usuario_user_id == user_id,
            UsuarioRol.rol_rol_id == rol_id,
        ).first()
        if existing:
            return existing
        try:
            user_rol = UsuarioRol(
                usuario_user_id=user_id,
                rol_rol_id=rol_id,
                fecha_asignacion=date.today(),
            )
            self.db.add(user_rol)
            self.db.commit()
            self.db.refresh(user_rol)
            return user_rol
        except SQLAlchemyError:
            self.db.rollback()
            raise

    def get_user_roles(self, user_id: int) -> list[Rol]:
        return (
            self.db.query(Rol)
            .join(UsuarioRol, UsuarioRol.rol_rol_id == Rol.rol_id)
            .filter(UsuarioRol.usuario_user_id == user_id)
            .all()
        )

    def seed_default_roles(self):
        self.get_or_create_role("admin", "Administrador del sistema", 100)
        self.get_or_create_role("usuario", "Usuario regular", 1)
