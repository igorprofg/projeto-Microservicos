from app.crud.cliente import cliente_crud
from app.models.cliente import Cliente


def test_criar_cliente(db_session):
    novo = {"nome": "Igor", "cpf": "12345678900"}
    cliente = cliente_crud.create(db=db_session, cliente_data=novo)
    assert cliente.id is not None
    assert cliente.nome == "Igor"


def test_listar_clientes(db_session):
    todos = cliente_crud.get_all(db_session)
    assert isinstance(todos, list)


def test_obter_cliente(db_session):
    novo = cliente_crud.create(
        db_session, {"nome": "Maria", "cpf": "99999999900"}
    )
    cliente = cliente_crud.get(db_session, novo.id)
    assert cliente.id == novo.id


def test_atualizar_cliente(db_session):
    novo = cliente_crud.create(
        db_session, {"nome": "João", "cpf": "88888888800"}
    )
    atualizado = cliente_crud.update(
        db_session, novo.id, {"nome": "João Silva"}
    )
    assert atualizado.nome == "João Silva"


def test_soft_delete_cliente(db_session):
    novo = cliente_crud.create(
        db_session, {"nome": "Pedro", "cpf": "77777777700"}
    )
    cliente_crud.delete(db_session, novo.id)
    resultado = cliente_crud.get(db_session, novo.id)
    assert resultado is None
