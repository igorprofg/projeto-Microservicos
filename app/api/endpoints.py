from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.cliente import Cliente, ClienteCreate, ClienteUpdate
from app.schemas.pedido import Pedido, PedidoCreate, PedidoUpdate
from app.crud.cliente import cliente_crud
from app.crud.pedido import pedido_crud

router = APIRouter()

# CLIENTES:

@router.post("/clientes", response_model=Cliente, status_code=201, tags=["Clientes"])
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    return cliente_crud.create(db=db, cliente_data=cliente.model_dump())


@router.get("/clientes", response_model=list[Cliente], tags=["Clientes"])
def listar_clientes(db: Session = Depends(get_db)):
    return cliente_crud.get_all(db)


@router.get("/clientes/{cliente_id}", response_model=Cliente, tags=["Clientes"])
def obter_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = cliente_crud.get(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente


@router.put("/clientes/{cliente_id}", response_model=Cliente, tags=["Clientes"])
def atualizar_cliente(cliente_id: int, dados: ClienteUpdate, db: Session = Depends(get_db)):
    atual = cliente_crud.update(db, cliente_id, dados.model_dump())
    if not atual:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return atual


@router.delete("/clientes/{cliente_id}", status_code=204, tags=["Clientes"])
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    deletado = cliente_crud.delete(db, cliente_id)
    if not deletado:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return


#  PEDIDOS:

@router.post("/pedidos", response_model=Pedido, status_code=201, tags=["Pedidos"])
def criar_pedido(pedido: PedidoCreate, db: Session = Depends(get_db)):
    return pedido_crud.create(db=db, pedido_data=pedido.model_dump())


@router.get("/pedidos", response_model=list[Pedido], tags=["Pedidos"])
def listar_pedidos(db: Session = Depends(get_db)):
    return pedido_crud.get_all(db)


@router.get("/pedidos/{pedido_id}", response_model=Pedido, tags=["Pedidos"])
def obter_pedido(pedido_id: int, db: Session = Depends(get_db)):
    pedido = pedido_crud.get(db, pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return pedido


@router.put("/pedidos/{pedido_id}", response_model=Pedido, tags=["Pedidos"])
def atualizar_pedido(pedido_id: int, dados: PedidoUpdate, db: Session = Depends(get_db)):
    atualizado = pedido_crud.update(db, pedido_id, dados.model_dump())
    if not atualizado:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return atualizado


@router.delete("/pedidos/{pedido_id}", status_code=204, tags=["Pedidos"])
def deletar_pedido(pedido_id: int, db: Session = Depends(get_db)):
    deletado = pedido_crud.delete(db, pedido_id)
    if not deletado:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return
