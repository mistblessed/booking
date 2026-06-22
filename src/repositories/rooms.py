from datetime import date

from pydantic import BaseModel
from sqlalchemy import select, insert, func

from src.models.bookings import BookingsORM
from src.repositories.base import BaseRepository
from src.models.rooms import RoomsORM
from src.schemas.rooms import Rooms
from src.database import engine

class RoomsRepository(BaseRepository):
    model = RoomsORM
    schema = Rooms

    async def get_all(self, hotel_id):
        quary = select(self.model).filter_by(hotel_id=hotel_id)
        result = await self.session.execute(quary)     
        return [self.schema.model_validate(row) for row in result.scalars().all()]
    
    async def add(self, hotel_id: int, data: BaseModel):
        values = data.model_dump()
        values['hotel_id'] = int(hotel_id)

        stmt = (insert(self.model)
                .values(**values)
                .returning(self.model))
        result = await self.session.execute(stmt)
        row = result.scalars().one_or_none()
        if row is None:
            return None
        return self.schema.model_validate(row)
    
    async def get_filtered_by_time(
    self,
    hotel_id: int,
    date_from: date,
    date_to: date,
):

        rooms_cnt = (
            select(
                BookingsORM.rooms_id,
                func.count().label("rooms_booked")
            )
            .filter(
                BookingsORM.date_from <= date_to,
                BookingsORM.date_to >= date_from
            )
            .group_by(BookingsORM.rooms_id)
            .cte(name="rooms_cnt")
        )
        
        rooms_left_table = (
            select(
                RoomsORM.id.label("room_id"),
                (RoomsORM.quantity - func.coalesce(rooms_cnt.c.rooms_booked, 0)).label("rooms_left")
            )
            .select_from(RoomsORM)
            .outerjoin(rooms_cnt, RoomsORM.id == rooms_cnt.c.rooms_id)
            .cte(name="rooms_left_table")
        )

        rooms_ids_from_hotel = (
            select(RoomsORM.id)
            .select_from(RoomsORM)
            .filter_by(hotel_id=hotel_id)
            .subquery('rooms_ids_from_hotel')
        )
        
        rooms_ids_to_get = (
            select(rooms_left_table.c.room_id)
            .filter(rooms_left_table.c.rooms_left > 0, 
                    rooms_left_table.c.room_id.in_(rooms_ids_from_hotel),
                    )
        )
        
        #print(rooms_ids_to_get.compile(bind=engine, compile_kwargs={"literal_binds": True}))

        return await self.get_filtered(RoomsORM.id.in_(rooms_ids_to_get))
        


