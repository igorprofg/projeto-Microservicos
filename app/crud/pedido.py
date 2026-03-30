from sqlalchemy.orm import Session
from app.models.pedido import Pedido


class PedidoCRUD:

    def create(self, db: Session, pedido_data: dict):
        db_pedido = Pedido(**pedido_data)
        db.add(db_pedido)
        db.commit()
        db.refresh(db_pedido)
        return db_pedido

    def get_all(self, db: Session):
        # Retorna apenas pedidos ativos
        return db.query(Pedido).filter(Pedido.is_deleted == 0).all()

    def get(self, db: Session, pedido_id: int):
        # Retorna apenas pedidos não deletados
        return (
            db.query(Pedido)
            .filter(Pedido.id == pedido_id, Pedido.is_deleted == 0)
            .first()
        )

    def update(self, db: Session, pedido_id: int, pedido_data: dict):
        pedido = (
            db.query(Pedido)
            .filter(Pedido.id == pedido_id, Pedido.is_deleted == 0)
            .first()
        )
        if not pedido:
            return None

        for campo, valor in pedido_data.items():
            setattr(pedido, campo, valor)

        db.commit()
        db.refresh(pedido)
        return pedido

    def delete(self, db: Session, pedido_id: int):
        pedido = (
            db.query(Pedido)
            .filter(Pedido.id == pedido_id, Pedido.is_deleted == 0)
            .first()
        )
        if not pedido:
            return None

        pedido.is_deleted = 1
        db.commit()
        return {"message": "Pedido deletado (soft delete) com sucesso."}


pedido_crud = PedidoCRUD()
