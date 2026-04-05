from models.user_models import User
from repositories.user_repositories import UserRepository
from core.security import SecurityService



class AuthService:
    @staticmethod # diz que e uma função usada em classe para organização
    def authenticate_user(email, password, session):
        user = UserRepository.get_user_by_email(session, email)

        if not user:
            return False

        elif not SecurityService.verify_password(password, user.password):
            return False
        
        #logica de verificação do usuario no banco

        return user
    
    def login(email, password, session) -> dict:

        user = AuthService.authenticate_user(email, password, session)

        if not user:
            return None
        
        acess_token = SecurityService.create_access_token(user.id)

        return acess_token
    

'''    
POST /login
    ↓
Router
    ↓
AuthService.login()
    ↓
UserRepository.get_user_by_email()
    ↓
Security.verify_password()
    ↓
Security.create_access_token()
    ↓
retorna token'''