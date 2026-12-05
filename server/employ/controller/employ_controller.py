from fastapi import APIRouter
from server.employ.service.employ_service import select_employs
from server.employ.entity.employ import Employ
router = APIRouter(prefix="/employ", tags=["员工"])

@router.get("/list")
def find_list() -> list[Employ]:
    return select_employs()

