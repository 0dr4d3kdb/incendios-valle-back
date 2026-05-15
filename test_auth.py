from app.db.database import SessionLocal
from app.services.auth_service import AuthService

db = SessionLocal()

auth_service = AuthService(db)

try:

    user = auth_service.register_user(
        pnombre="Daniel",
        snombre="Ignacio",
        papellido="Betancourt",
        sapellido="Jerez",
        email="daniel@test.com",
        telefono="123456789",
        password="123456"
    )

    print("Usuario creado")
    print(user.email)

except Exception as e:
    print(e)

db.close()