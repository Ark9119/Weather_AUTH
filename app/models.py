from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base


class User(Base):
    """Модель пользователя."""
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(
        String(100), unique=True, index=True, nullable=False
    )
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    city: Mapped[str] = mapped_column(
        String(100), nullable=False, default='москва'
    )

    def __repr__(self):
        return (
            f"<User(id={self.id}, username={self.username}, city={self.city})>"
        )
