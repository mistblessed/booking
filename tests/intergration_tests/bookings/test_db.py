from datetime import date

from src.schemas.bookings import BookingRequest


async def test_booking_crud(db):
    user_id = (await db.users.get_all())[0].id
    rooms_id = (await db.rooms.get_all(1))[0].id
    bookings_data = BookingRequest(
        rooms_id=rooms_id,
        date_to=date(year=2026, month=5, day=28),
        date_from=date(year=2026, month=7, day=28),
        users_id=user_id,
        price=100,
    )
    new_bookings_data = await db.bookings.add(bookings_data)
    await db.commit()
    print(f"{new_bookings_data=}")
