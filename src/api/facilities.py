from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from src.services.facilities import FacilitiesService
from src.schemas.dependencies import DBDep
from src.schemas.facilities import FacilitiesAdd


router_facilities = APIRouter(prefix="/facilities", tags=["Удобства"])


@router_facilities.get("", summary="Получить удобства")
@cache(expire=10)
async def get_facilities(db: DBDep):
    return await FacilitiesService(db).get_all_facilities()


@router_facilities.post("", summary="Добавить удобство")
async def add_facilities(db: DBDep, data: FacilitiesAdd = Body()):
    result = await FacilitiesService(db).add_facilities(data)

    return {"success": "ok", "data": result}
