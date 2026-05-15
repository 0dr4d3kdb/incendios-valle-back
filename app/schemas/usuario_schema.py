import re
from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr, field_validator


class RolResponse(BaseModel):
    rol_id: int
    nombre_rol: str
    descripcion: Optional[str] = None
    nivel_acceso: Optional[int] = None

    model_config = {"from_attributes": True}


class UsuarioCreate(BaseModel):
    pnombre: str
    snombre: Optional[str] = None
    papellido: str
    sapellido: Optional[str] = None
    email: EmailStr
    telefono: Optional[str] = None
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("El password debe tener al menos 6 caracteres")
        if not re.search(r"[A-Z]", v):
            raise ValueError("El password debe contener al menos una mayúscula")
        if not re.search(r"[a-z]", v):
            raise ValueError("El password debe contener al menos una minúscula")
        if not re.search(r"\d", v):
            raise ValueError("El password debe contener al menos un número")
        if not re.search(r"[!@#$%^&*(),.?\:{}|<>_\-+]", v):
            raise ValueError("El password debe contener al menos un carácter especial")
        return v


class UsuarioUpdate(BaseModel):
    pnombre: Optional[str] = None
    snombre: Optional[str] = None
    papellido: Optional[str] = None
    sapellido: Optional[str] = None
    telefono: Optional[str] = None


class UsuarioResponse(BaseModel):
    user_id: int
    pnombre: str
    snombre: Optional[str] = None
    papellido: str
    sapellido: Optional[str] = None
    email: EmailStr
    telefono: Optional[str] = None
    fecha_registro: Optional[date] = None
    ultimo_login: Optional[date] = None
    roles: list[RolResponse] = []

    model_config = {"from_attributes": True}
