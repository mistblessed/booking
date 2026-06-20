from fastapi import Query, APIRouter

from src.schemas.hotels import HotelAdd, HotelPATCH
from schemas.dependencies import PaginationDep
from src.database import session_maker
from src.repositories.hotels import HotelsRepository




router_hotels = APIRouter(prefix='/hotels', tags=['Отели'])

@router_hotels.get('', summary='Вывести отель/отели')
async def get_hotels(
            pagination: PaginationDep,
            location: str | None = Query(None, description='Адрес отеля'),
            title: str | None = Query(None, description="Название отеля")
               ):
    per_page = pagination.per_page or 5
    async with session_maker() as session:
        return await HotelsRepository(session).get_all(
            location=location, 
            title=title, 
            limit=per_page or 5, 
            offset=per_page * (pagination.page - 1))
    

@router_hotels.post('', summary='Добавить отель')
async def create_hotel(hotel_data: HotelAdd):
    async with session_maker() as session:
        result = await HotelsRepository(session).add(hotel_data)
        await session.commit()
        return {'status': 'ok', 'data': result}

@router_hotels.put('/{hotel_id}', summary='Изменить все параметры отеля')
async def update_hotel(hotel_id: int, hotel_data: HotelAdd):
    async with session_maker() as session:
        await HotelsRepository(session).edit(data=hotel_data, is_path=False, id=hotel_id)
        await session.commit()
    return {'status': 'ok'}

@router_hotels.patch('/{hotel_id}', summary='Изменить часть параметров отеля')
async def update_patch_hotel(hotel_id: int, hotels_data: HotelPATCH):
    async with session_maker() as session:
        await HotelsRepository(session).edit(data=hotels_data, is_path=True, id=hotel_id)
        await session.commit()
    return {'status': 'ok'} 


@router_hotels.delete('/{hotel_id}', summary='Удалить отель', description='Позволяет удалить один отель')
async def delete_hotel(hotel_id: int):
    async with session_maker() as session:
        await HotelsRepository(session).delete(id=hotel_id)
        await session.commit()
    return {'status': 'ok'}

@router_hotels.get('/{hotel_id}', summary='Получить один отель')
async def get_one_hotel(hotel_id: int):
    async with session_maker() as session:
        return await HotelsRepository(session).get_one_or_none(id=hotel_id)
        