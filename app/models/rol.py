from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Rol(Base):
    __tablename__ = "rol"

    rol_id = Column(Integer, primary_key=True, index=True)
    nombre_rol = Column(String(30), nullable=False)
    descripcion = Column(String(50))
    nivel_acceso = Column(Integer)