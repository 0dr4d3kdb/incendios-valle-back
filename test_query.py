from app.db.database import SessionLocal
from app.models.usuario import Usuario

db = SessionLocal()

usuarios = db.query(Usuario).all()

for usuario in usuarios:
    print(usuario.user_id)
    print(usuario.pnombre)
    print(usuario.email)
    print("-----------")

db.close()