from fastapi import Depends, HTTPException
from jose import JWTError, jwt
from sqlalchemy.orm import Session, sessionmaker

from main import ALGOTITHM, SECRET_KEY, oauth2_schema


def verify_token(
    token: str = Depends(oauth2_schema), session: Session = Depends(get_session)
):
    try:
        dict_info = jwt.decode(token, SECRET_KEY, ALGOTITHM)
        id_usuario = int(dict_info["sub"])

    except JWTError:
        raise HTTPException(status_code=401, detail="access danied")

    user = session.query(Users).filter(Users.id == id_usuario).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not search")

    return user