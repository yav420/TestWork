from fastapi import FastAPI
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description="Система аутентификации и авторизации",
    version="1.0.0"
)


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