from sqlalchemy import select, func


from repositories.base import BaseRepository
from src.models.hotels import HotelsORM

class HotelsRepository(BaseRepository):
    model = HotelsORM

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

        return result.scalars().all()
    