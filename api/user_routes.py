from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas.user_schema import UserCreate, UserUpdate
from database.connection import get_session
from services.user_services import UserService
from schemas.user_schema import UserResponse


user_routes = APIRouter(
    prefix="/user",
    tags=["user"]
)


@user_routes.post("/", response_model=UserResponse)
async def create_user(
    user_schema: UserCreate,
    session: Session = Depends(get_session)
):

    return UserService.create_user(
        user_schema,
        session
    )


@user_routes.patch("/{id_user}", response_model=UserResponse)
async def update_user(
    id_user: int,
    user_schema: UserUpdate,
    session: Session = Depends(get_session)):

    return UserService.update_user(
        id_user,
        user_schema,
        session
    )

@user_routes.get("/", response_model=list[UserResponse])
async def all_users(
    session: Session = Depends(get_session)
    ):

    return UserService.list_users(session)

@user_routes.get("/{id}", response_model=UserResponse)
async def list_user(
    id: int,
    session: Session = Depends(get_session)):

    return UserService.get_user_by_id(
        id,
        session
    )



@user_routes.delete("/{id_user}")
async def delete_user(
    id_user: int,
    session: Session = Depends(get_session)):

    return UserService.delete_user(session, id_user)


# esse router aqui apenas recebe a faz o tratamento com o service e o service 
# chama o repository,  a partir disso ele retorna o Userservice que e minha 
#camada logica da api 

'''JSON da requisição
↓
UserCreate valida os dados
↓
Router recebe dados válidos
↓
Router chama UserService
↓
UserService aplica regras de negócio
↓
UserRepository salva no banco
↓
Objeto User retorna do banco
↓
FastAPI converte para UserResponse
↓
JSON de resposta é enviado'''


#NAO SE CRIA ROTAS ASSIM /CREATE_USER,  O METODO POST JA INFORMA QUE VOCE
# ESTA CRIANDO ALGO DENTRO DO BANCO 
#O GET INFORMA PROCURA 
#PATCH ATUALIZAÇÃO
# TODOS FICAM NA ROTA PADRÃO USER COM SEUS ATRIBUTOS DE FUNCIONALIDADE 