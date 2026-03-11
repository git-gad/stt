from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorGridFSBucket
from pathlib import Path
import asyncio


# client = AsyncIOMotorClient('mongodb://mongo:27017')
# db = client.podcast_db
# bucket = AsyncIOMotorGridFSBucket(db)

_client = None
_bucket = None


def _get_bucket():
    global _client, _bucket
    if _bucket is None:
        loop = asyncio.get_running_loop()
        _client = AsyncIOMotorClient('mongodb://mongo:27017', io_loop=loop)
        db = _client.podcast_db
        _bucket = AsyncIOMotorGridFSBucket(db)
    return _bucket

async def save_to_mongo(file_path: Path, file_id):
    try:
        _bucket = _get_bucket()
        
        with open(file_path, 'rb') as f:
            data = f.read()

        await _bucket.upload_from_stream(
            file_id,
            data,
            metadata={'type': 'wav'}
        )
        # print(f'file successfully saved to mongo, file id: {file_id}', flush=True)
    except Exception as e:
        # print(f'error while saving to mongo: {e}', flush=True)
        raise

         
        
