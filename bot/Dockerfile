# Telegram ботни доимий ишлатиш учун контейнер.
# Токен ва калитлар image ичига ёзилмайди: улар ишга туширишда муҳит ўзгарувчиси орқали берилади.
FROM python:3.12-slim

WORKDIR /app
COPY main.py .

ENV PYTHONUNBUFFERED=1
CMD ["python3", "main.py"]
