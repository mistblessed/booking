from pydantic import BaseModel, ConfigDict, Field

class RoomsADD(BaseModel):
    title: str | None = Field(None)
    description: str | None = Field(None)
    price: int | None = Field(None)
    quantity: int | None = Field(None)

class Rooms(RoomsADD):
    id: int
    hotel_id: int

    model_config = ConfigDict(from_attributes=True)

