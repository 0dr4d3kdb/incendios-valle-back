from sqlalchemy import Column, Integer, String, ForeignKey, Date
from app.db.database import Base

class SessionLogin(Base):
    __tablename__ = "session_login"

    session_login = Column(Integer, primary_key=True, index=True)
    fecha_login = Column(Date)
    ip_origen = Column(String(45))
    usuario_user_id = Column(Integer, ForeignKey("usuario.user_id"))