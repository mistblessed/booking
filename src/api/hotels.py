from datetime import date

from fastapi import Query, APIRouter
from fastapi_cache.decorator import cache

from src.schemas.hotels import HotelAdd, HotelPATCH
from src.schemas.dependencies import DBDep, PaginationDep


router_hotels = APIRouter(prefix='/hotels', tags=['Отели'])

@router_hotels.get('', summary='Вывести отель/отели')
@cache(expire=10)
async def get_hotels(
            pagination: PaginationDep,
            db: DBDep,
            location: str | None = Query(None, description='Адрес отеля'),
            title: str | None = Query(None, description="Название отеля"),
            date_from: date = Query(examples={"example": {"value": "2026-06-20"}}),
            date_to: date = Query(examples={"example": {"value": "2026-06-28"}}),
               ):
    per_page = pagination.per_page or 5
    return await db.hotels.get_filtered_by_time(
            date_from=date_from,
            date_to=date_to,
            location=location, 
            title=title, 
            limit=per_page or 5, 
            offset=per_page * (pagination.page - 1)
            )
    

@router_hotels.post('', summary='Добавить отель')
async def create_hotel(hotel_data: HotelAdd, 
                       db: DBDep):
    result = await db.hotels.add(hotel_data)
    await db.commit()
    return {'status': 'ok', 'data': result}

@router_hotels.put('/{hotel_id}', summary='Изменить все параметры отеля')
async def update_hotel(hotel_id: int, 
                       hotel_data: HotelAdd, 
                       db: DBDep):
    await db.hotels.edit(data=hotel_data, is_path=False, id=hotel_id)
    await db.commit()
    return {'status': 'ok'}

@router_hotels.patch('/{hotel_id}', summary='Изменить часть параметров отеля')
async def update_patch_hotel(hotel_id: int, 
                             hotels_data: HotelPATCH, 
                             db: DBDep):
    await db.hotels.edit(data=hotels_data, is_path=True, id=hotel_id)
    await db.commit()
    return {'status': 'ok'} 

@router_hotels.delete('/{hotel_id}', 
                      summary='Удалить отель', 
                      description='Позволяет удалить один отель')
async def delete_hotel(hotel_id: int, db: DBDep):
    await db.hotels.delete(id=hotel_id)
    await db.commit()
    return {'status': 'ok'}

@router_hotels.get('/{hotel_id}', 
                   summary='Получить один отель')
async def get_one_hotel(hotel_id: int, db: DBDep):
    return await db.hotels.get_one_or_none(id=hotel_id)
        