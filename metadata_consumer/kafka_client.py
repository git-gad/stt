from confluent_kafka import Consumer
import os


conf = {
    'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP'),
    'group.id': 'metadata-consumer',
    'auto.offset.reset': 'earliest',
    'enable.auto.commit': False
}

consumer = Consumer(conf)

consumer.subscribe([os.getenv('KAFKA_TOPIC')])