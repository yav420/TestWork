from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import User, Resource, AccessRule
from app.core.security import get_current_user


async def check_permission(
        user: User,
        resource_name: str,
        permission: str,
        db: AsyncSession
) -> bool:

    result = await db.execute(select(Resource).where(Resource.name == resource_name))
    resource = result.scalar_one_or_none()

    if not resource:
        return False

    for role in user.roles:
        query = select(AccessRule).where(
            AccessRule.role_id == role.id,
            AccessRule.resource_id == resource.id
        )
        rule_result = await db.execute(query)
        rule = rule_result.scalar_one_or_none()

        if rule:
            if getattr(rule, permission, False):
                return True

    return False


def require_permission(resource_name: str, permission: str):
    async def _check(
            current_user: User = Depends(get_current_user),
            db: AsyncSession = Depends(get_db)
    ):
        has_access = await check_permission(current_user, resource_name, permission, db)

        if not has_access:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Недостаточно прав: требуется {permission} для {resource_name}"
            )

        return True

    return _check