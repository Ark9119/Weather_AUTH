# Weather Auth Service

Микросервис для аутентификации пользователей и хранения их городов. Использует FastAPI, SQLAlchemy и JWT токены.

## Все проекты экосистемы
- https://github.com/Ark9119/Weather_AUTH
- https://github.com/Ark9119/Weather
- https://github.com/Ark9119/Weather_bot
- https://github.com/Ark9119/Weather_web

## Описание

Этот микросервис предоставляет:
- Регистрацию и аутентификацию пользователей
- Хранение городов пользователей в базе данных
- JWT токены для авторизации
- API для получения города пользователя другими микросервисами

## Лицензия: 
[![License](https://img.shields.io/badge/License-View-blue)](LICENSE)

## Установка

1. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

4. Обязательно измените `SECRET_KEY` в `.env` файле на безопасный случайный ключ!

5. Запустите сервер:
```bash
uvicorn app.main:app --reload --port 8002
```

Сервис будет доступен по адресу: http://127.0.0.1:8002

Документация API доступна по адресу: http://127.0.0.1:8002/docs

## Запуск в Docker

1. Создайте файл `.env` на основе примера:
```bash
cp env.example .env
```

2. Обязательно измените `SECRET_KEY` в `.env` файле на безопасный случайный ключ!

3. Соберите и запустите контейнер:
```bash
docker compose up --build -d
```

4. Сервис будет доступен по адресу: http://localhost:8002

5. Для остановки:
```bash
docker compose down
```

## API Эндпоинты

### Аутентификация

#### POST /auth/register
Регистрация нового пользователя.

**Тело запроса:**
```json
{
  "username": "user123",
  "password": "password123",
  "city": "москва"
}
```

**Ответ:**
```json
{
  "id": 1,
  "username": "user123",
  "city": "москва"
}
```

#### POST /auth/login
Вход пользователя и получение JWT токена.

**Тело запроса:**
```json
{
  "username": "user123",
  "password": "password123"
}
```

**Ответ:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

#### GET /auth/me
Получение информации о текущем пользователе (требует токен).

**Заголовки:**
```
Authorization: Bearer <token>
```

**Ответ:**
```json
{
  "id": 1,
  "username": "user123",
  "city": "москва"
}
```

### Пользователи

#### GET /users/me
Получение профиля текущего пользователя (требует токен).

#### GET /users/me/city
Получение города текущего пользователя (требует токен).

**Ответ:**
```json
{
  "city": "москва"
}
```

#### PUT /users/me/city
Обновление города текущего пользователя (требует токен).

**Тело запроса:**
```json
{
  "city": "санкт-петербург"
}
```

#### GET /users/{username}/city
Получение города пользователя по username (для использования другими микросервисами).

**Ответ:**
```json
{
  "city": "москва",
  "username": "user123"
}
```

#### GET /users/validate-token
Валидация токена (для использования другими микросервисами).

**Заголовки:**
```
Authorization: Bearer <token>
```

**Ответ:**
```json
{
  "username": "user123"
}
```

## Использование в других микросервисах

### Пример запроса города пользователя:

```python
import httpx

async def get_user_city(username: str, auth_token: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://127.0.0.1:8002/users/{username}/city",
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        if response.status_code == 200:
            return response.json()["city"]
        return None
```

### Пример проверки токена:

```python
import httpx

async def validate_token(token: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://127.0.0.1:8002/users/validate-token",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            return response.json()["username"]
        return None
```

## База данных

По умолчанию используется SQLite база данных `weather_auth.db` в корне проекта.

Для использования PostgreSQL измените `DATABASE_URL` в `.env`:
```
DATABASE_URL=postgresql://user:password@localhost/weather_auth
```

## Безопасность

- Пароли хранятся в захешированном виде (bcrypt)
- Используются JWT токены с настраиваемым временем жизни
- Обязательно измените `SECRET_KEY` в продакшене!
- Настройте CORS в `app/main.py` для вашего окружения

## Структура проекта

```
weather_auth/
├── app/
│   ├── __init__.py
│   ├── main.py              # Главный файл приложения
│   ├── database.py          # Настройка базы данных
│   ├── models.py            # SQLAlchemy модели
│   ├── schemas.py           # Pydantic схемы
│   ├── auth.py              # JWT и пароли
│   ├── dependencies.py      # Зависимости FastAPI
│   └── routes/
│       ├── __init__.py
│       ├── auth.py          # Эндпоинты аутентификации
│       └── users.py         # Эндпоинты пользователей
├── .env.example
├── requirements.txt
└── README.md
```

