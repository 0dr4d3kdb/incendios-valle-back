from sqlalchemy import Column, Integer, ForeignKey, Date
from app.db.database import Base

class UsuarioRol(Base):
    __tablename__ = "usuario_rol"

    user_rol_id = Column(Integer, primary_key=True, index=True)
    usuario_user_id = Column(Integer, ForeignKey("usuario.user_id"))
    rol_rol_id = Column(Integer, ForeignKey("rol.rol_id"))
    fecha_asignacion = Column(Date)