from pydantic import BaseModel, EmailStr
from datetime import datetime



#   SCHEMAS DE CLIENTE


class ClientBase(BaseModel):
    name: str
    email: EmailStr


class ClientCreate(ClientBase):
    pass


class ClientUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None

    class Config:
        from_attributes = True


class Client(ClientBase):
    id: int
    created_at: datetime
    is_deleted: int

    class Config:
        from_attributes = True


#     SCHEMAS DE ORDER


class OrderBase(BaseModel):
    client_id: int
    status: str
    description: str | None = None


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    status: str | None = None
    description: str | None = None

    class Config:
        from_attributes = True


class Order(OrderBase):
    id: int
    created_at: datetime
    is_deleted: int

    class Config:
        from_attributes = True
