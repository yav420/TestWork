from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app import schemas
from app.models import User, Role, Resource, AccessRule
from app.database import get_db
from app.core.security import get_current_user

router = APIRouter(prefix="/admin", tags=["admin"])

async def require_admin(
        current_user: User = Depends(get_current_user)
) -> User:
    if not any(role.name == "admin" for role in current_user.roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Требуются права администратора"
        )
    return current_user

@router.get("/rules", response_model=list[schemas.AccessRuleOut])
async def list_rules(
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(select(AccessRule))
    return result.scalars().all()


@router.post("/rules", response_model=schemas.AccessRuleOut, status_code=201)
async def create_rule(
        rule: schemas.AccessRuleCreate,
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    role_result = await db.execute(select(Role).where(Role.id == rule.role_id))
    if not role_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Роль не найдена")

    resource_result = await db.execute(select(Resource).where(Resource.id == rule.resource_id))
    if not resource_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Ресурс не найден")

    db_rule = AccessRule(**rule.model_dump())
    db.add(db_rule)
    await db.commit()
    await db.refresh(db_rule)
    return db_rule


@router.delete("/rules/{rule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_rule(
        rule_id: int,
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(delete(AccessRule).where(AccessRule.id == rule_id))
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Правило не найдено")
    await db.commit()
    return None

@router.get("/roles", response_model=list[schemas.RoleOut])
async def list_roles(
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(select(Role))
    return result.scalars().all()


@router.post("/roles", response_model=schemas.RoleOut, status_code=201)
async def create_role(
        role: schemas.RoleBase,
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(select(Role).where(Role.name == role.name))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Роль с таким именем уже существует")

    db_role = Role(**role.model_dump())
    db.add(db_role)
    await db.commit()
    await db.refresh(db_role)
    return db_role

@router.get("/resources", response_model=list[schemas.ResourceOut])
async def list_resources(
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(select(Resource))
    return result.scalars().all()


@router.post("/resources", response_model=schemas.ResourceOut, status_code=201)
async def create_resource(
        resource: schemas.ResourceBase,
        db: AsyncSession = Depends(get_db),
        admin: User = Depends(require_admin)
):
    result = await db.execute(select(Resource).where(Resource.name == resource.name))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Ресурс с таким именем уже существует")

    db_resource = Resource(**resource.model_dump())
    db.add(db_resource)
    await db.commit()
    await db.refresh(db_resource)
    return db_resource