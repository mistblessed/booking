from datetime import date

from sqlalchemy import select, func

from src.repositories.mappers.mappers import HotelDataMapper
from src.repositories.utils import rooms_ids_for_booking
from src.models.rooms import RoomsORM
from src.schemas.hotels import Hotel
from src.repositories.base import BaseRepository
from src.models.hotels import HotelsORM

class HotelsRepository(BaseRepository):
    model = HotelsORM
    mapper = HotelDataMapper
        
    async def get_filtered_by_time(
            self,
            date_from: date,
            date_to: date,
            location, 
            title, 
            limit,
            offset
            ) -> list[Hotel]:
        rooms_ids_to_get = rooms_ids_for_booking(date_from=date_from, date_to=date_to)

        hotels_ids = (
            select(RoomsORM.hotel_id)
            .select_from(RoomsORM)
            .filter(RoomsORM.id.in_(rooms_ids_to_get))
        )

        filtered_hotels = select(HotelsORM).filter(HotelsORM.id.in_(hotels_ids))
        if location:
            filtered_hotels = filtered_hotels.where(func.lower(HotelsORM.location).contains(location.strip().lower()))
        if title:
            filtered_hotels = filtered_hotels.where(func.lower(HotelsORM.title).contains(title.strip().lower()))
        filtered_hotels = (
            filtered_hotels
            .limit(limit)
            .offset(offset))
        
        result = await self.session.execute(filtered_hotels)

        return [self.mapper.map_to_domain_entity(hotel) for hotel in result.scalars().all()]

        
        

        


    