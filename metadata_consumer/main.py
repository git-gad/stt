from kafka_client import consumer
from elasticsearch import Elasticsearch, helpers
import json
import os
from logger import get_logger
from analyzer.main import analyze_text


logger = get_logger(__name__)
es = Elasticsearch(os.getenv('ELASTICSEARCH_URL'))


buffer = []
BATCH_SIZE = 10


while True:
    msg = consumer.poll(1.0)
    
    if msg and not msg.error():
        # print('processing event strated')
        doc = json.loads(msg.value().decode('utf-8'))
        
        analysis = analyze_text(doc.get('text', ''))

        buffer.append({
            '_index': 'podcasts',
            '_id': doc.get('id'),
            '_source': {
                'id': doc.get('id'),
                'path': doc.get('path'),
                'name': doc.get('name'),
                'size': doc.get('size'),
                'created_at': doc.get('created at'),
                'text': doc.get('text', ''),
                'total_words': analysis.get('total_words'),
                'more_dang_occurrences': analysis.get('more_dang_occurrences'),
                'less_dang_occurrences': analysis.get('less_dang_occurrences'),
                'normal_words': analysis.get('normal_words'),
                'more_dang_pct': analysis.get('more_dang_pct'),
                'less_dang_pct': analysis.get('less_dang_pct'),
                'normal_pct': analysis.get('normal_pct'),
                **analysis,
            }
        })  
        
        # print(len(buffer))
        
        if len(buffer) >= BATCH_SIZE:
            # print('saving to elastic index started')
            success_count, error_items = helpers.bulk(es, buffer)
            # print(f'success: {success_count}, errors: {len(error_items)}', flush=True)
            logger.info(f'success: {success_count}, errors: {len(error_items)}')
            consumer.commit()
            buffer.clear()
            
        
        
