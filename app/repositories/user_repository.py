from sqlalchemy.exc import SQLAlchemyError

from app.models.usuario import Usuario


class UserRepository:

    def __init__(self, db):
        self.db = db

    def get_all_users(self):
        return self.db.query(Usuario).all()

    def get_user_by_email(self, email: str):
        return self.db.query(Usuario).filter(
            Usuario.email == email
        ).first()

    def get_user_by_id(self, user_id: int):
        return self.db.query(Usuario).filter(
            Usuario.user_id == user_id
        ).first()

    def create_user(self, user: Usuario):
        try:
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user
        except SQLAlchemyError:
            self.db.rollback()
            raise

    def update_last_login(self, user: Usuario, fecha):
        try:
            user.ultimo_login = fecha
            self.db.commit()
            self.db.refresh(user)
            return user
        except SQLAlchemyError:
            self.db.rollback()
            raise

    def delete_user(self, user: Usuario):
        try:
            self.db.delete(user)
            self.db.commit()
        except SQLAlchemyError:
            self.db.rollback()
            raise
