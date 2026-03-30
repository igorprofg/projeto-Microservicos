import pika
import os
import json
import time

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://user:password@localhost:5672/")
EXCHANGE_NAME = 'events_exchange' 
QUEUE_NAME = 'worker_queue' 

def callback(ch, method, properties, body):
    """Função chamada quando uma mensagem é recebida."""
    try:
        event_message = json.loads(body)
        event_type = event_message.get("type", "UNKNOWN")
        
        print(f"\n[WORKER] Recebido evento: {event_type}")
        print(f"[WORKER] Payload: {event_message.get('payload')}")
        
        
        # Confirma que a mensagem foi processada com sucesso
        ch.basic_ack(delivery_tag=method.delivery_tag)
        
    except json.JSONDecodeError:
        print(f"[WORKER ERROR] Falha ao decodificar JSON: {body}")
        # Rejeita a mensagem para que ela volte para a fila 
        ch.basic_reject(delivery_tag=method.delivery_tag, requeue=True)
    except Exception as e:
        print(f"[WORKER ERROR] Erro inesperado: {e}")
        ch.basic_reject(delivery_tag=method.delivery_tag, requeue=True)


def start_worker():
    """Inicia o consumo de mensagens."""
    print("Iniciando Worker...")
    max_retries = 10
    
    for attempt in range(max_retries):
        try:
            # Tenta conectar ao RabbitMQ (usando a URL do ambiente)
            params = pika.URLParameters(RABBITMQ_URL)
            connection = pika.BlockingConnection(params)
            channel = connection.channel()

            channel.exchange_declare(exchange=EXCHANGE_NAME, exchange_type='fanout', durable=True)

            # Declara a Fila
            # exclusive=True: a fila será deletada quando a conexão fechar
            # queue='': o RabbitMQ gerra um nome unico para essa fila
            result = channel.queue_declare(queue='', exclusive=True) 
            queue_name = result.method.queue
            
            # Liga a fila à Exchange (agora o Worker recebe todos os eventos)
            channel.queue_bind(exchange=EXCHANGE_NAME, queue=queue_name)
            
            print(f" [WORKER] Aguardando mensagens na Exchange '{EXCHANGE_NAME}'. Para sair, pressione CTRL+C")
            
            channel.basic_consume(
                queue=queue_name, 
                on_message_callback=callback, 
                auto_ack=False 
            )
            
            channel.start_consuming()
            break 

        except pika.exceptions.AMQPConnectionError as e:
            print(f"[WORKER] Falha de conexão. Tentando novamente em {attempt+1}s... ({e})")
            time.sleep(attempt + 1)
        except Exception as e:
            print(f"[WORKER] Erro fatal durante a inicialização: {e}")
            break

if __name__ == '__main__':
    start_worker()