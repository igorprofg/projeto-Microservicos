from app.crud.pedido import pedido_crud
from app.crud.cliente import cliente_crud


def criar_cliente(db):
    return cliente_crud.create(
        db, {"nome": "Cliente Teste", "cpf": "55555555500"}
    )


def test_criar_pedido(db_session):
    cliente = criar_cliente(db_session)
    novo = {"cliente_id": cliente.id, "descricao": "Pedido 1", "status": "Pendente"}

    pedido = pedido_crud.create(db_session, novo)

    assert pedido.id is not None
    assert pedido.cliente_id == cliente.id


def test_listar_pedidos(db_session):
    pedidos = pedido_crud.get_all(db_session)
    assert isinstance(pedidos, list)


def test_obter_pedido(db_session):
    cliente = criar_cliente(db_session)
    novo = pedido_crud.create(
        db_session, {"cliente_id": cliente.id, "descricao": "Teste", "status": "OK"}
    )
    pedido = pedido_crud.get(db_session, novo.id)
    assert pedido.id == novo.id


def test_atualizar_pedido(db_session):
    cliente = criar_cliente(db_session)
    novo = pedido_crud.create(
        db_session, {"cliente_id": cliente.id, "descricao": "A", "status": "Pendente"}
    )
    atualizado = pedido_crud.update(
        db_session, novo.id, {"descricao": "B"}
    )
    assert atualizado.descricao == "B"


def test_soft_delete_pedido(db_session):
    cliente = criar_cliente(db_session)
    novo = pedido_crud.create(
        db_session, {"cliente_id": cliente.id, "descricao": "X", "status": "Pendente"}
    )
    pedido_crud.delete(db_session, novo.id)
    resultado = pedido_crud.get(db_session, novo.id)
    assert resultado is None
