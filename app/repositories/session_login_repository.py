from datetime import date

from sqlalchemy.exc import SQLAlchemyError

from app.models.session_login import SessionLogin


class SessionLoginRepository:

    def __init__(self, db):
        self.db = db

    def create_login_record(self, user_id: int, ip_origen: str = "") -> SessionLogin:
        try:
            record = SessionLogin(
                fecha_login=date.today(),
                ip_origen=ip_origen,
                usuario_user_id=user_id,
            )
            self.db.add(record)
            self.db.commit()
            self.db.refresh(record)
            return record
        except SQLAlchemyError:
            self.db.rollback()
            raise
