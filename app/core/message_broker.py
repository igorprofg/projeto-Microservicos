import pika
import os
import json
import datetime
from uuid import uuid4

# Lê a URL de conexão do ambiente
RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://user:password@localhost:5672/")

def get_rabbitmq_connection():
    """Tenta conectar ao RabbitMQ."""
    params = pika.URLParameters(RABBITMQ_URL)
    connection = pika.BlockingConnection(params)
    return connection

def publish_event(event_name: str, payload: dict, exchange_name: str = 'events_exchange'):
    """
    Padroniza, serializa e publica um evento no RabbitMQ.
    O evento segue o padrão de Eventos de Domínio.
    """
    try:
        connection = get_rabbitmq_connection()
        channel = connection.channel()
        
        # Garante que a Exchange existe (do tipo fanout para enviar a todos os consumidores)
        channel.exchange_declare(exchange=exchange_name, exchange_type='fanout', durable=True)
        
        # 1. Padronizar a Estrutura do Evento (Requisito 2.2)
        event_message = {
            "eventId": str(uuid4()),
            "type": event_name,
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "payload": payload
        }
        
        # 2. Publicar
        channel.basic_publish(
            exchange=exchange_name,
            routing_key='', # Para fanout, a routing_key é ignorada
            body=json.dumps(event_message),
            properties=pika.BasicProperties(
                delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE # Torna a mensagem persistente
            )
        )
        print(f"[RabbitMQ] Evento '{event_name}' publicado com sucesso.")
        connection.close()

    except pika.exceptions.AMQPConnectionError as e:
        print(f"[ERRO RabbitMQ] Não foi possível conectar: {e}")
    
    except Exception as e:
        print(f"[ERRO] Falha ao publicar evento: {e}")