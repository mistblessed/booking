from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from services.booking import BookingService
from src.schemas.dependencies import DBDep, UserIdDep
from src.schemas.bookings import BookingRequest, BookingADDRequest


router_booking = APIRouter(prefix="/booking", tags=["Бронирования"])


@router_booking.post("", summary="Добавить новое бронирование")
async def add_booking(db: DBDep, user_id: UserIdDep, data: BookingADDRequest = Body()):
    return_data = await BookingService(db).add_booking(user_id, data)
    return {"status": "ok", "data": return_data}


@router_booking.get("", summary="Получить все бронирования")
@cache(expire=20)
async def get_all_bookings(db: DBDep):
    return await BookingService(db).get_all_bookings()


@router_booking.get("/me", summary="Пользователь получить свои бронирования")
@cache(expire=20)
async def get_my_bookings(db: DBDep, user_id: UserIdDep):
   return await BookingService(db).get_my_bookings(user_id)
