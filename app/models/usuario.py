from sqlalchemy import Column, Integer, String, Date
from app.db.database import Base

class Usuario(Base):
    __tablename__ = "usuario"

    user_id = Column(Integer, primary_key=True, index=True)
    pnombre = Column(String(30), nullable=False)
    snombre = Column(String(30))
    papellido = Column(String(30), nullable=False)
    sapellido = Column(String(30))
    email = Column(String(50), unique=True, nullable=False)
    telefono = Column(String(20))
    fecha_registro = Column(Date)
    ultimo_login = Column(Date)
    password = Column(String(255), nullable=False)