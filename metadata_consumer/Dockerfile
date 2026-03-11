FROM python:3.11-slim

WORKDIR /app


COPY metadata_consumer/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY logger.py .
COPY metadata_consumer/ ./

CMD ["python", "main.py"]