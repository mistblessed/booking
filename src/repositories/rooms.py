from pydantic import BaseModel
from sqlalchemy import select, insert

from repositories.base import BaseRepository
from src.models.rooms import RoomsORM
from src.schemas.rooms import Rooms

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