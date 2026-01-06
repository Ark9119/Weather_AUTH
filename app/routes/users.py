"""Эндпоинты для работы с пользователями."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..schemas import UserResponse, CityUpdate
from ..dependencies import get_current_user, verify_token


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
def get_user_profile(current_user: User = Depends(get_current_user)):
    """Получение профиля текущего пользователя."""
    return current_user


@router.delete("/me", response_model=dict)
def delete_user_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Удаление аккаунта текущего пользователя."""
    try:
        db.delete(current_user)
        db.commit()
        return {
            "message": "Аккаунт успешно удален",
            "detail": (
                f"Пользователь {current_user.username} был удален из системы"
            )
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ошибка при удалении аккаунта: {str(e)}"
        )


@router.get("/me/city", response_model=dict)
def get_user_city(current_user: User = Depends(get_current_user)):
    """Получение города текущего пользователя."""
    return {"city": current_user.city}


@router.put("/me/city", response_model=UserResponse)
def update_user_city(
    city_data: CityUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Обновление города текущего пользователя."""
    current_user.city = city_data.city
    db.commit()
    db.refresh(current_user)
    return current_user


@router.get("/{username}/city", response_model=dict)
def get_user_city_by_username(username: str, db: Session = Depends(get_db)):
    """Получение города пользователя по username (для других микросервисов)."""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь не найден"
        )
    return {"city": user.city, "username": user.username}


@router.get("/validate-token", response_model=dict)
def validate_token_endpoint(token_data: dict = Depends(verify_token)):
    """Валидация токена (для использования другими микросервисами)."""
    return token_data
