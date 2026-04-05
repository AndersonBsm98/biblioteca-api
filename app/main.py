import os 
from dotenv import load_dotenv
from fastapi import FastAPI
from database.connection import engine
from models.user_models import User
from database.base import Base
from passlib.context import CryptContext

Base.metadata.create_all(bind=engine)

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGOTITHM = os.getenv("ALGOTITHM")
ACESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACESS_TOKEN_EXPIRE_MINUTES"))


app = FastAPI()

bcrypt_context = CryptContext(schemes=["argon2"], deprecated="auto")
from api.book_routes import book_routes
from api.loan_routes import loan_routes 
from api.user_routes import user_routes 
from api.auth_routes import auth_routes 

app.include_router(book_routes)
app.include_router(loan_routes)
app.include_router(user_routes)
app.include_router(auth_routes)


