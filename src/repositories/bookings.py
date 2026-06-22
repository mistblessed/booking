from sqlalchemy import insert, func
from src.schemas.bookings import Booking
from src.services.auth import AuthService


from repositories.base import BaseRepository
from src.models.bookings import BookingsORM

class BookingsRepository(BaseRepository):
    model = BookingsORM
    schema = Booking
