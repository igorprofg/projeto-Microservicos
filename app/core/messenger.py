import pika
import os
import json
from datetime import datetime, timezone
import uuid

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
RABBITMQ_USER = os.getenv("RABBITMQ_USER", "guest")
RABBITMQ_PASSWORD = os.getenv("RABBITMQ_PASSWORD", "guest")

def get_connection():
    """Cria e retorna uma conexão Pika."""
    credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD)
    params = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        port=5672,
        credentials=credentials,
        heartbeat=600 # Mantém a conexão ativa
    )
    return pika.BlockingConnection(params)

def publish_event(event_type: str, payload: dict, exchange_name: str = 'orders'):
    """Publica um evento padronizado no RabbitMQ."""
    
    # 1. Padronizar a estrutura do evento
    event = {
        "eventId": str(uuid.uuid4()),
        "type": event_type,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "payload": payload
    }
    
    body = json.dumps(event, default=str)
    
    # 2. Publicar
    try:
        connection = get_connection()
        channel = connection.channel()
        
        # Garante que o exchange existe
        channel.exchange_declare(exchange=exchange_name, exchange_type='topic', durable=True)
        
        # A routing_key é o próprio event_type
        channel.basic_publish(
            exchange=exchange_name,
            routing_key=event_type,
            body=body,
            properties=pika.BasicProperties(
                delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE # Mensagem persistente
            )
        )
        print(f" [x] Evento '{event_type}' publicado.")
        connection.close()
        
    except pika.exceptions.AMQPConnectionError as e:
        print(f" [!] Erro ao conectar ao RabbitMQ: {e}")