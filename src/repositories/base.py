from sqlalchemy import select, insert, update, delete
from pydantic import BaseModel

from src.repositories.mappers.base import DataMapper

class BaseRepository:
    model = None
    mapper: DataMapper = None

    def __init__(self, session):
        self.session = session

    async def get_filtered(self, *filter, **filter_by):
        quary = (
            select(self.model)
            .filter(*filter)
            .filter_by(**filter_by)
        )
        result = await self.session.execute(quary)     
        return [self.mapper.map_to_domain_entity(row) for row in result.scalars().all()]

    async def get_all(self, *args, **kwargs):
        return await self.get_filtered()
        
    
    async def get_one_or_none(self, **filter_by):
        quary = select(self.model).filter_by(**filter_by)
        result = await self.session.execute(quary)
        row = result.scalars().one_or_none()
        if row is None:
            return None
        return self.mapper.map_to_domain_entity(row)
    
    async def add(self, data: BaseModel):
        stmt = (insert(self.model)
                .values(**data.model_dump())
                .returning(self.model))
        result = await self.session.execute(stmt)
        row = result.scalars().one_or_none()
        if row is None:
            return None
        return self.mapper.map_to_domain_entity(row)
    
    async def add_bulk(self, data: list[BaseModel]):
        stmt = (insert(self.model)
                .values([item.model_dump() for item in data]))
        await self.session.execute(stmt)
    
    async def edit(self, data: BaseModel, is_path: bool = False, **filter_by):
        edit = (update(self.model)
                .filter_by(**filter_by)
                .values(**data.model_dump(exclude_unset=is_path)))
        await self.session.execute(edit)
        
    
    async def delete(self, **filter_by):
        delete_model = delete(self.model).filter_by(**filter_by)
        await self.session.execute(delete_model)
    

