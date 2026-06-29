from repositories.mappers.mappers import BookingDataMapper
from src.schemas.bookings import Booking
from src.repositories.base import BaseRepository
from src.models.bookings import BookingsORM

class BookingsRepository(BaseRepository):
    model = BookingsORM
    model = BookingDataMapper
