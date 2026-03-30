from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.db import Base


class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    descricao = Column(String)
    status = Column(String, default="Pendente")
    is_deleted = Column(Integer, default=0)  
