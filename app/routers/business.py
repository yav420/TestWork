from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict

from app.core.permissions import require_permission
from app.core.security import get_current_user
from app.models import User

router = APIRouter(prefix="/business", tags=["business"])

mock_products: List[Dict] = [
    {"id": 1, "name": "Laptop", "price": 1000},
    {"id": 2, "name": "Phone", "price": 500},
]

mock_orders: List[Dict] = []


@router.get("/products")
async def get_products(
    is_allowed: bool = Depends(require_permission("products", "read")),
    current_user: User = Depends(get_current_user)
):
    return {
        "status": "success",
        "data": mock_products,
        "accessed_by": current_user.email
    }


@router.post("/products", status_code=201)
async def create_product(
    is_allowed: bool = Depends(require_permission("products", "create")),
    current_user: User = Depends(get_current_user)
):
    new_product = {"id": len(mock_products) + 1, "name": "New Item", "price": 0}
    mock_products.append(new_product)
    return {
        "status": "created",
        "data": new_product,
        "created_by": current_user.email
    }


@router.get("/orders")
async def get_orders(
    is_allowed: bool = Depends(require_permission("orders", "read")),
    current_user: User = Depends(get_current_user)
):
    return {
        "status": "success",
        "data": mock_orders,
        "accessed_by": current_user.email
    }


@router.post("/orders", status_code=201)
async def create_order(
    is_allowed: bool = Depends(require_permission("orders", "create")),
    current_user: User = Depends(get_current_user)
):
    new_order = {"id": len(mock_orders) + 1, "item": "Something", "user": current_user.email}
    mock_orders.append(new_order)
    return {
        "status": "created",
        "data": new_order
    }