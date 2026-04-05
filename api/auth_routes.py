from fastapi import APIRouter, Depends
from schemas.auth_schema import LoginRequest
from database.connection import get_session
from services.auth_service import AuthService
from fastapi import HTTPException


auth_routes = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@auth_routes.post("/login")
async def login(login_schema: LoginRequest, session=Depends(get_session)):
    token = AuthService.login(login_schema.email,
                                          login_schema.password,
                                            session)
    if not token:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    
    return {
        "access_token": token,
        "token_type": "bearer"
    }