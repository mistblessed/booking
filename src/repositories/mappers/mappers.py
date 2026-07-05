from src.models.facilities import FacilitiesORM
from src.schemas.facilities import Facilities
from src.models.bookings import BookingsORM
from src.models.rooms import RoomsORM
from src.models.users import UsersORM
from src.schemas.bookings import Booking
from src.schemas.rooms import Rooms, RoomsWithRels
from src.schemas.users import User
from src.models.hotels import HotelsORM
from src.schemas.hotels import Hotel
from src.repositories.mappers.base import DataMapper


class HotelDataMapper(DataMapper):
    db_model = HotelsORM
    schema = Hotel


class RoomDataMapper(DataMapper):
    db_model = RoomsORM
    schema = Rooms


class RoomDataWithRelsMapper(DataMapper):
    db_model = RoomsORM
    schema = RoomsWithRels


class UserDataMapper(DataMapper):
    db_model = UsersORM
    schema = User


class BookingDataMapper(DataMapper):
    db_model = BookingsORM
    schema = Booking


class FacilitiesDataMapper(DataMapper):
    db_model = FacilitiesORM
    schema = Facilities
