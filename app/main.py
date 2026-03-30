from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from app.api.endpoints import router
from app.core.db import Base, engine

def create_tables():
    Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microserviço - CRUD e Mensageria",
    description="Implementação de CRUD, PostgreSQL, RabbitMQ e Docker Compose.",
    version="1.0.0",
)

# Criar tabelas no startup
@app.on_event("startup")
def on_startup():
    create_tables()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas principais
app.include_router(router)
