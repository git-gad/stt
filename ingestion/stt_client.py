from vosk import Model, KaldiRecognizer
import asyncio
import wave
import json


model = Model('model')

def transcribe_sync(path):
    wf = wave.open(path, 'rb')
    rec = KaldiRecognizer(model, wf.getframerate())

    text = []

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text.append(result['text'])

    final = json.loads(rec.FinalResult())
    text.append(final['text'])

    return " ".join(text)

async def transcribe(path):
    return await asyncio.to_thread(transcribe_sync, path)
