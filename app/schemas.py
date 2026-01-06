"""Pydantic схемы для валидации данных."""
from pydantic import BaseModel, Field
from typing import Optional
from sqlalchemy import Column


class UserCreate(BaseModel):
    """Схема для создания пользователя."""
    username: str = Field(..., min_length=3, max_length=100, description="Имя пользователя")
    password: str = Field(..., min_length=6, description="Пароль")
    city: str = Field(..., max_length=100, description="Город")


class UserLogin(BaseModel):
    """Схема для входа пользователя."""
    username: str = Field(..., description="Имя пользователя")
    password: str = Field(..., description="Пароль")


class UserResponse(BaseModel):
    """Схема для ответа с данными пользователя."""
    id: int
    username: str
    city: Optional[str] = None

    class Config:
        from_attributes = True


class CityUpdate(BaseModel):
    """Схема для обновления города."""
    city: str = Field(..., max_length=100, description="Новый город")


class Token(BaseModel):
    """Схема для токена доступа."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Схема для данных токена."""
    username: str | None = None
