from sqlalchemy import select, insert
from pydantic import BaseModel

class BaseRepository:

    model = None

    def __init__(self, session):
        self.session = session

    async def get_all(self, *args, **kwargs):
        quary = select(self.model)
        result = await self.session.execute(quary)
        return result.scalars().all()
    
    async def get_one_or_none(self, **filter_by):
        quary = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(quary)
        return result.scalars().one_or_none()
    
    async def add(self, data: BaseModel):
        stmt = (insert(self.model)
                .values(**data.model_dump())
                .returning(self.model))
        result = await self.session.execute(stmt)
        return result.scalar_one()
        
    

