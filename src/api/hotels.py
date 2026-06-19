from fastapi import Query, APIRouter
from sqlalchemy import insert, select, func
import asyncio

from src.schemas.hotels import Hotel, HotelPATCH
from schemas.dependencies import PaginationDep
from src.database import session_maker, engine
from src.models.hotels import HotelsORM
from repositories.hotels import HotelsRepository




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
async def create_hotel(hotel_data: Hotel):
    async with session_maker() as session:
        result = await HotelsRepository(session).add(hotel_data)
        await session.commit()
        return {'status': 'ok', 'data': result}

@router_hotels.put('/{hotel_id}', summary='Изменить все параметры отеля')
def update_hotel(hotel_id: int, hotel_data: Hotel):
    global hotels
    hotel = [hotel for hotel in hotels if hotel['id'] == hotel_id][0]
    hotel['title'] = hotel_data.title
    hotel['name'] = hotel_data.name
    return {'status': 'ok'}

@router_hotels.patch('/{hotel_id}', summary='Изменить часть параметров отеля')
def update_patch_hotel(hotel_id: int, hotels_data: HotelPATCH):
    global hotels
    hotel = [hotel for hotel in hotels if hotel['id'] == hotel_id][0]
    if hotels_data.title:
        hotel['title'] = hotels_data.title
    if hotels_data.name:
        hotel['name'] = hotels_data.name
    return {'status': 'ok'} 


@router_hotels.delete('/{hotel_id}', summary='Удалить отель', description='Позволяет удалить один отель')
def delete_hotel(hotel_id: int):
    global hotels
    hotels = [hotel for hotel in hotels if hotel['id'] != hotel_id]
    return {'status': 'ok'}