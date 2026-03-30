from pydantic import BaseModel


class PedidoBase(BaseModel):
    cliente_id: int
    descricao: str
    status: str | None = None


class PedidoCreate(PedidoBase):
    pass


class PedidoUpdate(BaseModel):
    descricao: str | None = None
    status: str | None = None


class Pedido(BaseModel):
    id: int
    cliente_id: int
    descricao: str
    status: str
    is_deleted: int

    class Config:
        from_attributes = True
