from pydantic import BaseModel, EmailStr, Field, field_validator, ValidationInfo
from typing import Optional


class UserBase(BaseModel):
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None
    is_active: bool = True


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="Минимум 6 символов")
    password_confirm: str = Field(..., min_length=6, description="Повторите пароль")

    @field_validator('password_confirm')
    @classmethod
    def passwords_match(cls, v: str, info: ValidationInfo) -> str:
        if info.data.get('password') != v:
            raise ValueError('Пароли не совпадают')
        return v


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None


class User(UserBase):
    id: int

    model_config = {"from_attributes": True}