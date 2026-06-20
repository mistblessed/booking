from sqlalchemy import select, func
from src.schemas.hotels import Hotel


from repositories.base import BaseRepository
from src.models.hotels import HotelsORM

class HotelsRepository(BaseRepository):
    model = HotelsORM
    schema = Hotel

    async def get_all(self, 
                      location, 
                      title, 
                      limit,
                      offset):
        quary = select(HotelsORM)
        if location:
            quary = quary.where(func.lower(HotelsORM.location).contains(location.strip().lower()))
        if title:
            quary = quary.where(func.lower(HotelsORM.title).contains(title.strip().lower()))
        quary = (
            quary
            .limit(limit)
            .offset(offset))
        result = await self.session.execute(quary)

        return [Hotel.model_validate(hotel, from_attributes=True) for hotel in result.scalars().all()]
    