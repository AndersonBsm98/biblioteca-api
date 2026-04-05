from pydantic import BaseModel
from typing import Optional 

class userSchema(BaseModel):
    name: str
    email: str


class UserCreate(userSchema):
    password: str


class UserResponse(userSchema):
    id: int
    admin: bool

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):

    name : Optional[str] = None #tipando como Optional qualquer campo pode ser 
    email : Optional[str] = None #Mudado sem quebrar o codigo
    password : Optional[str] = None


# UserBase define os campos comuns do usuário
# UserCreate representa os dados que o cliente envia para criar o usuário
# UserResponse representa os dados que a API retorna ao cliente
# O Pydantic converte automaticamente objetos em JSON seguindo essas estruturas