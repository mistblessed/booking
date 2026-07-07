


from datetime import date

from src.schemas.hotels import HotelAdd, HotelPATCH
from src.schemas.dependencies import PaginationDep
from src.services.base import BaseService


class HotelService(BaseService):
    async def get_filtered_by_time(self,                             
    pagination: PaginationDep,
    location: str | None,
    title: str | None,
    date_from: date,
    date_to: date,):
        per_page = pagination.per_page or 5
        return await self.db.hotels.get_filtered_by_time(
            date_from=date_from,
            date_to=date_to,
            location=location,
            title=title,
            limit=per_page or 5,
            offset=per_page * (pagination.page - 1),
        )
    
    async def get_hotel(self, hotel_id: int):
        return await self.db.hotels.get_one_or_none(id=hotel_id)
    
    async def add_hotel(self, hotel_data: HotelAdd):
        result = await self.db.hotels.add(hotel_data)
        await self.db.commit()
        return result
    
    async def put_hotel(self, hotel_id: int, hotel_data: HotelAdd):
        result = await self.db.hotels.edit(data=hotel_data, is_path=False, id=hotel_id)
        await self.db.commit()
        return result
    
    async def patch_hotel(self, hotel_id: int, hotels_data: HotelPATCH):
        result = await self.db.hotels.edit(data=hotels_data, is_path=True, id=hotel_id)
        await self.db.commit()
        return result
    
    async def delete_hotel(self, hotel_id: int):
        result = await self.db.hotels.delete(id=hotel_id)
        await self.db.commit()
        return result