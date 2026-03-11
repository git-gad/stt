import whisper
import asyncio


model = whisper.load_model('tiny')


async def transcribe(path):
    return await asyncio.to_thread(model.transcribe, path)

