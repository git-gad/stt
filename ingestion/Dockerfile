FROM python:3.11-slim

# для whisper
# RUN apt-get update && apt-get install -y \
#     ffmpeg \
#     && rm -rf /var/lib/apt/lists/*

WORKDIR /app


RUN apt-get update && apt-get install -y wget unzip

RUN pip install vosk

RUN wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip \
 && unzip vosk-model-small-en-us-0.15.zip \
 && mv vosk-model-small-en-us-0.15 model \
 && rm vosk-model-small-en-us-0.15.zip


COPY ingestion/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY logger.py .
COPY podcasts/ ./podcasts
COPY ingestion/ ./

CMD ["python", "main.py"]