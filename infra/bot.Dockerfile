FROM python:3.11-alpine

WORKDIR /app

COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/bot src/bot

ENV PYTHONPATH=/bot

CMD ["python", "-m", "src.bot.main"]