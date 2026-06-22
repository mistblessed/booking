from datetime import date, datetime
from pydantic import BaseModel, ConfigDict

class BookingADDRequest(BaseModel):
    rooms_id: int
    date_to: date
    date_from: date

class BookingRequest(BookingADDRequest):
    users_id: int
    price: int
    created_at: datetime

    
class Booking(BookingRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)