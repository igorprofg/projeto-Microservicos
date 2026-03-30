from pydantic import BaseModel


class ClienteBase(BaseModel):
    nome: str
    cpf: str


class ClienteCreate(ClienteBase):
    pass


class ClienteUpdate(BaseModel):
    nome: str | None = None
    cpf: str | None = None


class Cliente(BaseModel):
    id: int
    nome: str
    cpf: str
    is_deleted: int

    class Config:
        from_attributes = True
