from sqlalchemy import delete, insert, select

from src.repositories.mappers.mappers import FacilitiesDataMapper
from src.repositories.base import BaseRepository
from src.models.facilities import FacilitiesORM, RoomsFacilitiesORM
from src.schemas.facilities import Facilities, RoomsFacilities

class FacilitiesRepisitory(BaseRepository):
    model = FacilitiesORM
    mapper = FacilitiesDataMapper


class RoomsFacilitiesRepisitory(BaseRepository):
    model = RoomsFacilitiesORM
    mapper = FacilitiesDataMapper

    async def set_room_facilities(self, room_id: int, facilities_its: list[int]):
        query=(
            select(self.model.facilities_id)
            .filter_by(rooms_id=room_id)
        )
        res = await self.session.execute(query)

        current_facilities_ids = res.scalars().all()
        ids_to_delete = list(set(current_facilities_ids) - set(facilities_its))
        ids_to_append = list(set(facilities_its) - set(current_facilities_ids))

        if ids_to_delete:
            dalete_m2m_facilities_stmt = (
                delete(RoomsFacilitiesORM)
                .filter(
                    self.model.rooms_id==room_id,
                    self.model.facilities_id.in_(ids_to_delete)
                    ))
            await self.session.execute(dalete_m2m_facilities_stmt)
            
        if ids_to_append:
            append_m2m_facilities_stmt = (
                insert(RoomsFacilitiesORM)
                .values([{"rooms_id": room_id, "facilities_id": f_id} for f_id in ids_to_append])
            )
            await self.session.execute(append_m2m_facilities_stmt)
            
