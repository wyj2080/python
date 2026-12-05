from fastapi import APIRouter
from . import order_controller

api_router = APIRouter()
api_router.include_router(order_controller.router)
