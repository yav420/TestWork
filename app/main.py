from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users_router, auth_router, business_router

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