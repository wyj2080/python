from fastapi import APIRouter
from server.employ.service.employ_service import select_employs
router = APIRouter(prefix="/order", tags=["订单"])

@router.get("/list")
def find_list():
    return select_employs()

