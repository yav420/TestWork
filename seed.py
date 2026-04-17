import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import AsyncSessionLocal
from app.models import User, Role, Resource, AccessRule
from app.models.role import user_roles
from app.core.security import get_password_hash


async def seed():
    async with AsyncSessionLocal() as db:
        print("Заполнение базы данных тестовыми данными...")

        resources = [
            Resource(name="users"),
            Resource(name="products"),
            Resource(name="orders"),
            Resource(name="reports"),
        ]
        db.add_all(resources)
        await db.flush()
        await db.refresh(resources[0])
        await db.refresh(resources[1])
        await db.refresh(resources[2])
        await db.refresh(resources[3])

        res_users, res_products, res_orders, res_reports = resources
        print(f"Создано ресурсов: {len(resources)}")

        admin_role = Role(name="admin")
        manager_role = Role(name="manager")
        user_role = Role(name="user")

        db.add_all([admin_role, manager_role, user_role])
        await db.flush()
        await db.refresh(admin_role)
        await db.refresh(manager_role)
        await db.refresh(user_role)
        print(f"Создано ролей: 3")

        admin_rules = [
            AccessRule(role_id=admin_role.id, resource_id=res_users.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=True, delete=True, delete_all=True),
            AccessRule(role_id=admin_role.id, resource_id=res_products.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=True, delete=True, delete_all=True),
            AccessRule(role_id=admin_role.id, resource_id=res_orders.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=True, delete=True, delete_all=True),
            AccessRule(role_id=admin_role.id, resource_id=res_reports.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=True, delete=True, delete_all=True),
        ]

        manager_rules = [
            AccessRule(role_id=manager_role.id, resource_id=res_products.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=True, delete=False, delete_all=False),
            AccessRule(role_id=manager_role.id, resource_id=res_orders.id,
                       read=True, read_all=True, create=True, update=True,
                       update_all=False, delete=False, delete_all=False),
            AccessRule(role_id=manager_role.id, resource_id=res_reports.id,
                       read=True, read_all=False, create=False, update=False,
                       update_all=False, delete=False, delete_all=False),
        ]

        user_rules = [
            AccessRule(role_id=user_role.id, resource_id=res_products.id,
                       read=True, read_all=True, create=False, update=False,
                       update_all=False, delete=False, delete_all=False),
            AccessRule(role_id=user_role.id, resource_id=res_orders.id,
                       read=True, read_all=False, create=True, update=False,
                       update_all=False, delete=False, delete_all=False),
        ]

        db.add_all(admin_rules + manager_rules + user_rules)
        print(f"Создано правил доступа: {len(admin_rules + manager_rules + user_rules)}")

        admin_user = User(
            email="admin@testwork.ru",
            hashed_password=get_password_hash("admin123"),
            is_active=True,
            roles=[admin_role]
        )

        manager_user = User(
            email="manager@testwork.ru",
            hashed_password=get_password_hash("manager123"),
            is_active=True,
            roles=[manager_role]
        )

        test_user = User(
            email="user@testwork.ru",
            hashed_password=get_password_hash("user123"),
            is_active=True,
            roles=[user_role]
        )

        db.add_all([admin_user, manager_user, test_user])
        print("Создано пользователей: 3")

        await db.commit()

        print("\n База данных успешно заполнена!")
        print("\n Тестовые учётные данные:")
        print(" Админ:    admin@testwork.ru / admin123")
        print(" Менеджер: manager@testwork.ru / manager123")
        print(" Пользователь: user@testwork.ru / user123")


if __name__ == "__main__":
    asyncio.run(seed())