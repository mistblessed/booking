

from src.schemas.dependencies import UserIdDep
from src.schemas.bookings import BookingADDRequest, BookingRequest
from src.services.base import BaseService


class BookingService(BaseService):
    async def add_booking(self, user_id: UserIdDep, data: BookingADDRequest):
        room = await self.db.rooms.get_one_or_none(id=data.rooms_id)
        hotel = await self.db.hotels.get_one_or_none(id=room.hotel_id)

        room_price: int = room.price

        _booking_data = BookingRequest(
            users_id=user_id,
            price=room_price,
            **data.model_dump(),
        )

        return_data = await self.db.bookings.add_booking(_booking_data, hotel_id=hotel.id)
        await self.db.commit()
        return return_data
    
    async def get_all_bookings(self):
        return await self.db.bookings.get_all()
    
    async def get_my_bookings(self, user_id):
        return await self.db.bookings.get_filtered(users_id=user_id)