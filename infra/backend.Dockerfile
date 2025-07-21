FROM python:3.11-alpine

WORKDIR /app

COPY alembic.ini .
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p src/
COPY src/ src/
RUN rm -rf src/bot/ 

ENV PYTHONPATH=/app

RUN mkdir -p /app/src/uploads

CMD ["sh", "-c", "alembic upgrade head && \
     uvicorn src.api.run_fastapi:app --host 0.0.0.0 --port 8000"]