
FROM python:3.11-slim

WORKDIR /app

COPY app/ ./app
COPY tests/ ./tests

RUN pip install flask tensorflow numpy pytest

EXPOSE 5000

CMD ["python", "app/app.py"]
