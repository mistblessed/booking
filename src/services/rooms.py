

from datetime import date

from src.schemas.facilities import RoomsFacilitiesAdd
from src.schemas.rooms import RoomsADD, RoomsADDRequest, RoomsPatch, RoomsPatchRequest
from src.services.base import BaseService


class RoomService(BaseService):
    async def get_filtered_by_time(self, hotel_id: int, date_from: date, date_to: date):
        rooms_data = await self.db.rooms.get_filtered_by_time(
        hotel_id=hotel_id, date_from=date_from, date_to=date_to)
        return rooms_data
    
    async def get_one_room(self, hotels_id: int, rooms_id: int):
        room_data = await self.db.rooms.get_one_or_none(id=rooms_id, hotel_id=hotels_id)
        return room_data
    
    async def add_room(self, hotels_id, room_data: RoomsADDRequest):
        _room_data = RoomsADD(hotel_id=hotels_id, **room_data.model_dump())
        room = await self.db.rooms.add(_room_data)

        rooms_facilities_data = [
            RoomsFacilitiesAdd(rooms_id=room.id, facilities_id=f_id)
            for f_id in room_data.facilities_ids
        ]
        await self.db.rooms_facilities.add_bulk(rooms_facilities_data)
        await self.db.commit()
        return room
    
    async def edit_full_room(self, hotels_id: int, room_id: int, room_data: RoomsADDRequest):
        _room_data = RoomsADD(hotel_id=hotels_id, **room_data.model_dump())
        await self.db.rooms.edit(data=_room_data, id=int(room_id))
        await self.db.rooms_facilities.set_room_facilities(
            room_id=room_id, facilities_its=room_data.facilities_ids
        )
        await self.db.commit()

    async def delete_room(self, hotels_id, room_id):
        await self.db.rooms.delete(id=int(room_id), hotel_id=hotels_id)
        await self.db.commit()

    async def edit_part_room(self, hotels_id: int, room_id: int, room_data: RoomsPatchRequest):
        _room_data_dict = room_data.model_dump(exclude_unset=True)
        _room_data = RoomsPatch(hotel_id=hotels_id, **_room_data_dict)
        await self.db.rooms.edit(_room_data, id=room_id, is_path=True, hotel_id=hotels_id)
        if "facilities_ids" in _room_data_dict:
            await self.db.rooms_facilities.set_room_facilities(
                room_id=room_id, facilities_its=_room_data_dict["facilities_ids"]
            )
        await self.db.commit()

    
