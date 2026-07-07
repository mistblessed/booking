from datetime import date

from fastapi import Query, APIRouter
from fastapi_cache.decorator import cache

from src.services.hotels import HotelService
from src.schemas.hotels import HotelAdd, HotelPATCH
from src.schemas.dependencies import DBDep, PaginationDep


router_hotels = APIRouter(prefix="/hotels", tags=["Отели"])


@router_hotels.get("", summary="Вывести отель/отели")
@cache(expire=10)
async def get_hotels(
    pagination: PaginationDep,
    db: DBDep,
    location: str | None = Query(None, description="Адрес отеля"),
    title: str | None = Query(None, description="Название отеля"),
    date_from: date = Query(examples={"example": {"value": "2026-06-20"}}),
    date_to: date = Query(examples={"example": {"value": "2026-06-28"}}),
):
    hotels = await HotelService(db).get_filtered_by_time(
        pagination,
        location,
        title,
        date_from,
        date_to,
    )
    return {"status":"ok", "data": hotels}


@router_hotels.post("", summary="Добавить отель")
async def create_hotel(hotel_data: HotelAdd, db: DBDep):
    result = await HotelService(db).add_hotel(hotel_data)
    return {"status": "ok", "data": result}


@router_hotels.put("/{hotel_id}", summary="Изменить все параметры отеля")
async def update_hotel(hotel_id: int, hotel_data: HotelAdd, db: DBDep):
    result = await HotelService(db).put_hotel(hotel_id, hotel_data)
    return {"status": "ok"}


@router_hotels.patch("/{hotel_id}", summary="Изменить часть параметров отеля")
async def update_patch_hotel(hotel_id: int, hotels_data: HotelPATCH, db: DBDep):
    await HotelService(db).patch_hotel(hotel_id, hotels_data)
    return {"status": "ok"}


@router_hotels.delete(
    "/{hotel_id}", summary="Удалить отель", description="Позволяет удалить один отель"
)
async def delete_hotel(hotel_id: int, db: DBDep):
    await HotelService(db).delete_hotel(hotel_id)
    return {"status": "ok"}


@router_hotels.get("/{hotel_id}", summary="Получить один отель")
async def get_one_hotel(hotel_id: int, db: DBDep):
    return await HotelService(db).get_hotel(hotel_id)
