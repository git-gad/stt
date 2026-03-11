from kafka_client import consumer
from elasticsearch import Elasticsearch, helpers
import json
import os
from logger import get_logger


logger = get_logger(__name__)
es = Elasticsearch(os.getenv('ELASTICSEARCH_URL'))


buffer = []
BATCH_SIZE = 10


while True:
    msg = consumer.poll(1.0)
    
    if msg and not msg.error():
        # print('processing event strated')
        doc = json.loads(msg.value().decode('utf-8'))
        
        buffer.append({
            '_index': 'podcasts',
            '_id': doc['id'],
            '_source': doc
        })  
        
        # print(len(buffer))
        
        if len(buffer) >= BATCH_SIZE:
            # print('saving to elastic index started')
            success_count, error_items = helpers.bulk(es, buffer)
            # print(f'success: {success_count}, errors: {len(error_items)}', flush=True)
            logger.info(f'success: {success_count}, errors: {len(error_items)}')
            consumer.commit()
            buffer.clear()
            
        
        
