from app.db.database import SessionLocal
from app.services.auth_service import AuthService

db = SessionLocal()

auth_service = AuthService(db)

try:

    result = auth_service.login(
        "daniel@test.com",
        "123456"
    )

    print(result)

except Exception as e:
    print(e)

db.close()