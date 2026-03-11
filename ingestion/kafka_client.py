from confluent_kafka import Producer
import os
import json


KAFKA_BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP')


producer = Producer({
    'bootstrap.servers': KAFKA_BOOTSTRAP
})

topic = os.getenv('KAFKA_TOPIC')

def delivery_report(err, msg):
    if err:
        print(f'delivery failed: {err}')
    else:
        print(f'delivered to: {msg.topic()}')
        
def send_to_kafka(payload):
    producer.produce(
        topic,
        value=json.dumps(payload).encode('utf-8'),
        callback=delivery_report
    )
    producer.poll(0)