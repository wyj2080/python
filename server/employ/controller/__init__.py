from fastapi import APIRouter
from . import employ_controller

api_router = APIRouter()
api_router.include_router(employ_controller.router)
