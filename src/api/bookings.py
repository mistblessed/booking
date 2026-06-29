from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from src.schemas.dependencies import DBDep, UserIdDep
from src.schemas.bookings import BookingRequest, BookingADDRequest


router_booking = APIRouter(prefix='/booking', tags=['Бронирования'])

@router_booking.post('', summary='Добавить новое бронирование')
async def add_booking(db: DBDep, 
                      user_id: UserIdDep, 
                      data: BookingADDRequest = Body()):
    room = await db.rooms.get_one_or_none(id=data.rooms_id)
    room_price: int = room.price
    _booking_data = BookingRequest(
        users_id=user_id,
        price=room_price,
        **data.model_dump(),
    )

    return_data = await db.bookings.add(_booking_data)
    await db.commit()
    return {'status': 'ok', 'data': return_data}

@router_booking.get('', summary='Получить все бронирования')
@cache(expire=20)
async def get_all_bookings(db: DBDep):
    return await db.bookings.get_all()

@router_booking.get('/me', summary='Пользователь получить свои бронирования')
@cache(expire=20)
async def get_my_bookings(db: DBDep, user_id: UserIdDep):
    return await db.bookings.get_filtered(users_id=user_id)


