import asyncio
from app.database import AsyncSessionLocal
from app.core.permissions import check_permission
from app.models import User
from sqlalchemy import select


async def test():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.email == "admin@testwork.ru"))
        admin = result.scalar_one()

        can_delete = await check_permission(admin, "users", "delete_all", db)

        print(f" Admin может удалять users? {can_delete}")

        result_user = await db.execute(select(User).where(User.email == "user@testwork.ru"))
        normal_user = result_user.scalar_one()

        can_user_delete = await check_permission(normal_user, "users", "delete_all", db)

        print(f" User может удалять users? {can_user_delete}")

asyncio.run(test())