from sqlalchemy.orm import Session
from app.models.cliente import Cliente


class ClienteCRUD:

    def create(self, db: Session, cliente_data: dict):
        db_cliente = Cliente(**cliente_data)
        db.add(db_cliente)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

    def get_all(self, db: Session):
        # Retorna apenas clientes NÃO deletados
        return db.query(Cliente).filter(Cliente.is_deleted == 0).all()

    def get(self, db: Session, cliente_id: int):
        # Retorna apenas se não estiver deletado
        return (
            db.query(Cliente)
            .filter(Cliente.id == cliente_id, Cliente.is_deleted == 0)
            .first()
        )

    def update(self, db: Session, cliente_id: int, cliente_data: dict):
        cliente = (
            db.query(Cliente)
            .filter(Cliente.id == cliente_id, Cliente.is_deleted == 0)
            .first()
        )
        if not cliente:
            return None

        for campo, valor in cliente_data.items():
            setattr(cliente, campo, valor)

        db.commit()
        db.refresh(cliente)
        return cliente

    def delete(self, db: Session, cliente_id: int):
        # Soft Delete para marca como deletado
        cliente = (
            db.query(Cliente)
            .filter(Cliente.id == cliente_id, Cliente.is_deleted == 0)
            .first()
        )
        if not cliente:
            return None

        cliente.is_deleted = 1
        db.commit()
        return {"message": "Cliente deletado (soft delete) com sucesso."}


cliente_crud = ClienteCRUD()
