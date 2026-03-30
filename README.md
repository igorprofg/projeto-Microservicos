# Microserviço CRUD com Mensageria

# Feito por Igor Alessandretti e Nicollas Pilatti 

Matrículas: 

202839 - Igor Alessandretti

203191 - Nicollas Pilatti 


## Visão Geral

Este projeto implementa um microserviço em **FastAPI** que gerencia **Clientes** e **Pedidos** (CRUD completo), com integração com **RabbitMQ** para mensageria e persistência em **PostgreSQL**.  
O projeto é empacotado via **Docker** e orquestrado com **docker-compose**, permitindo levantar o ambiente completo com um único comando.

Funcionalidades principais:  

- CRUD completo de Clientes e Pedidos:
  - Listar, criar, atualizar e deletar (soft delete)
- Mensageria via RabbitMQ (publicação pronta, consumo pronto, mas não integrado aos endpoints)
- Persistência em PostgreSQL
- Contêinerização com Docker
- Documentação automática via **Swagger** em `/docs`
- Testes unitários para validação do CRUD
- Healthcheck em `/health` e logs estruturados

---

**Fluxo do sistema:**

1. Cliente envia requisição via Swagger (`/docs`) ou API.
2. CRUD manipula dados no PostgreSQL.
3. Mensageria (`messenger.py`) pode publicar eventos em RabbitMQ.
4. Consumidores podem processar eventos de forma assíncrona.

**Trade-offs e decisões de projeto:**

- **Mensageria:** Publicação pronta.Foco maior no CRUD funcional.  
- **Testes:** Apenas unitários implementados. Testes de integração foram deixados de fora para simplificar execução.  
- **Soft delete:** Implementado em vez de delete físico para segurança de dados.  
- **Contêinerização:** Uso de Docker Compose para facilitar setup local. 


## Executando o projeto: 

Suba todos os serviços com Docker Compose:

    sudo docker compose up -d --build

Acesse a API via Swagger:

    http://localhost:8000/docs
    
Deverá aparecer conforme a imagem: 

![Execução no Swagger](./Imagens_execucao/Swagger.png)

Ver logs da API:

    sudo docker compose logs -f api

Parar todos os serviços:

    sudo docker compose down

# Testando no Swagger: 

POST  / CRIAR

CLIENTE:

    {
      "nome": "Igor Alessandretti",
      "cpf": "12345678923"
    }


PEDIDOS: 

    {
      "cliente_id": 6,
      "descricao": "teste",
      "status": "pendente"
    }

Ao criar um cliente: 

![Execução no Swagger](./Imagens_execucao/criar_cliente.png)


Ao criar um pedido: 

![Execução no Swagger](./Imagens_execucao/criar_pedido.png)


# Testes de Unidade: 

Para testar, basta usar o comando: 

    sudo docker compose exec api pytest -v

![Execução no Swagger](./Imagens_execucao/teste_unidade.png)