from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

class BookingADDRequest(BaseModel):
    rooms_id: int
    date_to: date
    date_from: date

class BookingRequest(BookingADDRequest):
    users_id: int
    price: int
    created_at: Optional[datetime] = None
    
    def model_dump(self, **kwargs):
        data = super().model_dump(**kwargs)
        # Удаляем created_at, если он None
        if data.get('created_at') is None:
            data.pop('created_at', None)
        return data

    
class Booking(BookingRequest):
    id: int

    model_config = ConfigDict(from_attributes=True)


