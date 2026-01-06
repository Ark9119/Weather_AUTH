"""Модели базы данных."""
from sqlalchemy import Column, Integer, String
from .database import Base


class User(Base):
    """Модель пользователя."""
    __tablename__ = "users"

    id = Column(
        Integer, primary_key=True, index=True
    )
    username = Column(
        String(100), unique=True, index=True, nullable=False
    )
    password_hash = Column(
        String(255), nullable=False
    )
    city = Column(String(100), nullable=False, default="москва")

    def __repr__(self):
        return (
            f"<User(id={self.id}, username={self.username}, city={self.city})>"
        )
