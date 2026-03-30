import pika
import os
import json
import time

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")

EXCHANGES = ["clients", "orders"]

def consume_events():

    # Tentativa de conexão:
    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            break
        except:
            print(" [!] Waiting for RabbitMQ...")
            time.sleep(5)

    channel = connection.channel()

    # Criar filas e binds
    for ex in EXCHANGES:
        channel.exchange_declare(exchange=ex, exchange_type="topic", durable=True)

        queue_name = f"{ex}_audit"
        channel.queue_declare(queue=queue_name, durable=True)

        channel.queue_bind(queue=queue_name, exchange=ex, routing_key="#")

    print(" [*] Audit consumer running...")

    def callback(ch, method, properties, body):
        event = json.loads(body)

        print("\n" + "-" * 50)
        print(f"EVENT RECEIVED ({method.routing_key})")
        print(f"EVENT ID:   {event.get('eventId')}")
        print(f"TIMESTAMP:  {event.get('timestamp')}")
        print(f"PAYLOAD:    {event.get('payload')}")
        print("-" * 50)

        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_consume(queue="clients_audit", on_message_callback=callback)
    channel.basic_consume(queue="orders_audit", on_message_callback=callback)

    channel.start_consuming()
