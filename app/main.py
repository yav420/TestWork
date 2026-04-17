from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users_router, auth_router, business_router, admin_router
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
app = FastAPI(
    title="TestWork - Система аутентификации и авторизации",
    description="Собственная система доступа к ресурсам",
    version="1.0.0"
)


@app.on_event("startup")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(users_router)
app.include_router(auth_router)
app.include_router(business_router)
app.include_router(admin_router)



@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в TestWork API",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}