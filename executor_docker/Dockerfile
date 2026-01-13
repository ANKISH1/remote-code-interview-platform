FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    gcc g++ \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY runner.py /app/runner.py

ENTRYPOINT ["python3", "/app/runner.py"]
