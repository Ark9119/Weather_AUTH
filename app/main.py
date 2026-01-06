"""Главный файл приложения FastAPI."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import auth, users

# Создаем таблицы базы данных
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Weather Auth Service",
    description="Микросервис для аутентификации пользователей и хранения городов",
    version="1.0.0"
)

# Настройка CORS (можно настроить под ваши нужды)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем роутеры
app.include_router(auth.router)
app.include_router(users.router)


@app.get("/")
def root():
    """Корневой эндпоинт."""
    return {
        "message": "Weather Auth Service",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Проверка здоровья сервиса."""
    return {"status": "healthy"}
