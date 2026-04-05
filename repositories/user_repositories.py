from sqlalchemy.orm import Session
from models.user_models import User
from schemas.user_schema import userSchema
from fastapi import HTTPException

class UserRepository:
    @staticmethod
    def create_user( session: Session, user: User):

        session.add(user)

        session.commit()

        session.refresh(user)

        return user    

    @staticmethod
    def get_user_by_id( session: Session, user_id: int):
        
        id = session.query(User).filter(User.id == user_id).first()

        return id

    @staticmethod
    def get_user_by_email( session: Session, email: str):

        email__ = session.query(User).filter(User.email == email).first()

        return email__


    @staticmethod
    def list_users( session: Session):
        
        users = session.query(User).all()

        return users  
    
    @staticmethod
    def delete_user(session: Session, user_id: int):

        user = session.get(User, user_id)

        if not user:
            return False
        session.delete(user)
        session.commit()

        return True
    
    @staticmethod
    def update_user(session, user: User):
        session.add(user)

        session.commit()

        session.refresh(user)

        return user


# Aqui e a parte bruta do CRUD aqui nao tem nenhum tratamento,somente tradução 
# de python para sql, aqui nao tem nada de tratamento somente python para sql 