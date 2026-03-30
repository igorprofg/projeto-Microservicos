import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


from app.main import app

from app.core.db import Base, get_db

# IMPORTA OS MODELS REAIS DO CRUD !!!
from app.core.db import Client, Order

# Banco de testes (em memória)
TEST_DATABASE_URL = "sqlite:///:memory:"

def create_test_engine():
    return create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})

@pytest.fixture
def db_session():
    engine = create_test_engine()
    TestingSessionLocal = sessionmaker(bind=engine)

    # cria as tabelas do CRUD real
    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()

    yield session  

    session.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    return TestClient(app)
