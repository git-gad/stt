from pathlib import Path
from datetime import datetime
from kafka_client import send_to_kafka, producer
from mongo_client import save_to_mongo
import asyncio
import os
from logger import get_logger
from stt_client import transcribe


logger = get_logger(__name__)
data_directory = os.getenv('DATA_DIRECTORY')


async def process_files():
    tasks = []
    
    for path in Path(data_directory).rglob('*'):
        if path.is_file():
            file_id = path.name + str(path.stat().st_size)
        
            stt_result = await transcribe(str(path))
            text_from_audio = stt_result['text']
            
            
            data = {
                'id': file_id,
                'path': str(path.resolve()),
                'name': path.name,
                'size': path.stat().st_size,
                'created at': datetime.fromtimestamp(path.stat().st_ctime).isoformat(),
                'text': text_from_audio
            }
            
            print(text_from_audio, flush=True)

            try:
                send_to_kafka(data)
                logger.info(f'file successfully sent to kafka: {file_id}')
                # print(f'event sent to kafka successfully, file id: {file_id}', flush=True)
                 
            except Exception as e:
                # print(f'error while sending to kafka: {e}', flush=True)
                logger.error(f'kafka sending failed: {e}')
                 
            tasks.append(save_to_mongo(path, file_id))
             
    if tasks:
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for result in results:
            if isinstance(result, Exception):
                # print(f'mongo task failed: {result}', flush=True)
                logger.error(f'error while saving to mongo: {result}')
            else:
                logger.info(f'successfully saved to mongo: {result}')
        
    producer.flush()



if __name__ == '__main__':
    asyncio.run(process_files())
