FROM python:3.12-slim

WORKDIR /app

# Установка системных зависимостей (если нужны)
RUN apt-get update && \
    apt-get install -y curl bash && \
    rm -rf /var/lib/apt/lists/*

# Копируем и устанавливаем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY app/ ./app/

# Открываем порт 8002 (как в run.py)
EXPOSE 8002

# Запускаем приложение с uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]
