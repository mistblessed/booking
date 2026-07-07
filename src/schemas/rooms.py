from pydantic import BaseModel, ConfigDict, Field

from src.schemas.facilities import Facilities


class RoomsADDRequest(BaseModel):
    title: str | None = Field(None)
    description: str | None = Field(None)
    price: int | None = Field(None)
    quantity: int | None = Field(None)
    facilities_ids: list[int] | None = []


class RoomsADD(BaseModel):
    hotel_id: int
    title: str | None = Field(None)
    description: str | None = Field(None)
    price: int | None = Field(None)
    quantity: int | None = Field(None)


class Rooms(RoomsADD):
    id: int

    model_config = ConfigDict(from_attributes=True)


class RoomsWithRels(Rooms):
    facilities: list[Facilities]


class RoomsPatchRequest(BaseModel):
    title: str | None = Field(None)
    description: str | None = Field(None)
    price: int | None = Field(None)
    quantity: int | None = Field(None)
    facilities_ids: list[int] | None = []


class RoomsPatch(BaseModel):
    hotel_id: int | None = None
    title: str | None = Field(None)
    description: str | None = Field(None)
    price: int | None = Field(None)
    quantity: int | None = Field(None)
