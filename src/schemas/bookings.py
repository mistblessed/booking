from datetime import date
from pydantic import BaseModel, ConfigDict

class BookingADDRequest(BaseModel):
    rooms_id: int
    date_to: date
    date_from: date

class BookingRequest(BookingADDRequest):
    users_id: int
    price: int

    
class Booking(BookingRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)