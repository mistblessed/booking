from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import joinedload

from src.repositories.mappers.mappers import RoomDataMapper, RoomDataWithRelsMapper
from src.repositories.utils import rooms_ids_for_booking
from src.repositories.base import BaseRepository
from src.models.rooms import RoomsORM


class RoomsRepository(BaseRepository):
    model = RoomsORM
    mapper = RoomDataMapper

    async def get_all(self, hotel_id):
        quary = select(self.model).filter_by(hotel_id=hotel_id)
        result = await self.session.execute(quary)
        return [
            RoomDataMapper.map_to_domain_entity(row) for row in result.scalars().all()
        ]

    # async def add(self, hotel_id: int, data: BaseModel):
    #     values = data.model_dump()
    #     values['hotel_id'] = int(hotel_id)

    #     stmt = (insert(self.model)
    #             .values(**values)
    #             .returning(self.model))
    #     result = await self.session.execute(stmt)
    #     row = result.scalars().one_or_none()
    #     if row is None:
    #         return None
    #     return self.schema.model_validate(row)

    async def get_filtered_by_time(
        self,
        hotel_id: int,
        date_from: date,
        date_to: date,
    ):
        rooms_ids_to_get = rooms_ids_for_booking(
            hotel_id=hotel_id, date_from=date_from, date_to=date_to
        )

        quary = (
            select(self.model)
            .options(joinedload(self.model.facilities))
            .filter(RoomsORM.id.in_(rooms_ids_to_get))
        )
        result = await self.session.execute(quary)
        return [
            RoomDataWithRelsMapper.map_to_domain_entity(row)
            for row in result.unique().scalars().all()
        ]

    async def get_one_or_none(self, **filter_by):
        quary = (
            select(self.model)
            .options(joinedload(self.model.facilities))
            .filter_by(**filter_by)
        )
        result = await self.session.execute(quary)
        row = result.scalars().unique().one_or_none()
        if row is None:
            return None
        return RoomDataWithRelsMapper.map_to_domain_entity(row)
