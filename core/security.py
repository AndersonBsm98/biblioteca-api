from app.main import bcrypt_context
from datetime import datetime, timedelta, timezone
from jose import jwt
from app.main import ACESS_TOKEN_EXPIRE_MINUTES, ALGOTITHM, SECRET_KEY, bcrypt_context


class SecurityService:
    @staticmethod
    def create_access_token(id_user, token_duration=timedelta(ACESS_TOKEN_EXPIRE_MINUTES)):
        data_exp = datetime.now(timezone.utc) + token_duration
        # cria a data de expiração do token de 30 minutos
        dict_info = {"sub": str(id_user), "exp": data_exp}
        # cria a credencial de acesso do usuario
        econded_jwt = jwt.encode(dict_info, SECRET_KEY, ALGOTITHM)
        # faz a assinatura do dicionario com a secret key e com o hash
        # impossivel conseguir invadir
        return econded_jwt

    @staticmethod
    def verify_password(password, user_password):
        
        return bcrypt_context.verify(password, user_password)


