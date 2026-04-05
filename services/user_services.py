from repositories.user_repositories import UserRepository
from schemas.user_schema import UserCreate, UserUpdate
from fastapi import HTTPException, Depends
from app.main import bcrypt_context
from database.connection import get_session
from sqlalchemy.orm import Session
from models.user_models import User 

class UserService:
    @staticmethod
    def create_user(user_data: UserCreate, session):

        usuario_existente = UserRepository.get_user_by_email(
            session,
            user_data.email
            )
        
        if usuario_existente:
            raise HTTPException(
                status_code= 400,
                detail= "Email existente"
            )
        nome_lower = user_data.name.lower()

        email_normalizado = user_data.email.strip().lower()

        senha_cryptografada = bcrypt_context.hash(user_data.password)

        user = User(
            name=nome_lower,
            email=email_normalizado,
            password=senha_cryptografada,
            admin=False
        )

        create_user = UserRepository.create_user(session, user)

        return create_user 
    
#isso aqui seria toda a camada de regras de negocios dentro da minha api 
#antes de cria um user eu crio eu verifico email, nome e encripto a senha 
# nesse modo eu consigo dividir as resposabilidades 
# repositories fala com o banco 
# services toda camada logica do negocio
# api fica somente recebe o dado e entrega e é isso. 

    @staticmethod
    def get_user_by_id(user_id: int, session: Session):

        user = UserRepository.get_user_by_id(session, user_id)

        if not user:
            raise HTTPException(
                status_code= 404,
                detail= "usuario não encontrado"
            )
        
        return user

        """
        Responsabilidades esperadas:

        buscar usuário no repository

        verificar se usuário existe

        lançar erro 404 se não existir

        retornar usuário
        """

        pass



    @staticmethod
    def list_users(session: Session):

        return UserRepository.list_users(session)

        """
        Responsabilidades esperadas:

        chamar repository.list_users()

        retornar lista de usuários
        """

        pass



    @staticmethod
    def update_user(
        user_id: int,
        user_data: UserUpdate,
        session: Session
    ):
        
        user = UserRepository.get_user_by_id(session, user_id)

        if not user:
            raise HTTPException(
                status_code= 404,
                detail= "usuario não encontrado"
            )
        
        if user_data.email:
            email_normalizado = user_data.email.strip().lower()

            email_deddup = UserRepository.get_user_by_email(session, email_normalizado)

            if email_deddup and email_deddup.id != user_id:
                raise HTTPException(
                    status_code= 400,
                    detail= "email existente"
                )
            
            else:
                user.email = email_normalizado

        if user_data.name:

            user.name = user_data.name.strip().lower()


        if user_data.password:

            senha_cryptografada = bcrypt_context.hash(
            user_data.password
            )

            user.password = senha_cryptografada

        refresh_user = UserRepository.update_user(session, user)

        return refresh_user
        """
        Responsabilidades esperadas:

        verificar se usuário existe

        verificar se novo email já está em uso

        atualizar apenas campos enviados

        normalizar email se necessário

        salvar alterações no banco

        retornar usuário atualizado
        """

    



    @staticmethod
    def delete_user(session: Session, user_id: int):

        delete = UserRepository.delete_user(session, user_id)
            

        if not delete:
            raise HTTPException(
                status_code= 400,
                detail= "usuario não encontrado"
            )
        
        return {"Usuario deletado comm sucesso"}
            

        """
        Responsabilidades esperadas:

        verificar se usuário existe

        deletar usuário usando repository

        retornar mensagem de sucesso
        """
