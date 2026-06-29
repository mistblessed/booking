from datetime import date

from fastapi import APIRouter, Body, Query
from fastapi_cache.decorator import cache

from schemas.facilities import RoomsFacilitiesAdd
from src.schemas.rooms import RoomsADD, RoomsADDRequest, RoomsPatch, RoomsPatchRequest
from src.schemas.dependencies import DBDep

router_rooms = APIRouter(prefix='/hotels', tags=['Комнаты'])

@router_rooms.get('/{hotel_id}/rooms', 
                  summary='Получить все номера отеля')
@cache(expire=20)
async def get_all_rooms(
                hotel_id: int, 
                db: DBDep,
                date_from: date = Query(examples={"example": {"value": "2026-06-20"}}),
                date_to: date = Query(examples={"example": {"value": "2026-06-28"}}),
                ):
    rooms_data = await db.rooms.get_filtered_by_time(hotel_id=hotel_id, date_from=date_from, date_to=date_to)
    return {'data': rooms_data}
    
@router_rooms.get('/{hotels_id}/rooms/{rooms_id}', 
                  summary="Получить конкретный номер")
@cache(expire=20)
async def get_one_room(hotels_id: int, 
                       rooms_id: int, 
                       db: DBDep):
    room_data = await db.rooms.get_one_or_none(id=rooms_id, hotel_id=hotels_id)
    return {'data': room_data}
    
@router_rooms.post('/{hotels_id}/rooms', summary="Добавить комнату")
async def add_room(hotels_id, db: DBDep, room_data: RoomsADDRequest = Body()):
    _room_data = RoomsADD(hotel_id=hotels_id, **room_data.model_dump())
    room = await db.rooms.add(_room_data)

    rooms_facilities_data = [RoomsFacilitiesAdd(rooms_id=room.id, facilities_id=f_id) for f_id in room_data.facilities_ids]
    await db.rooms_facilities.add_bulk(rooms_facilities_data)
    await db.commit()
    return {'success': 'ok', 'data': room}
    
@router_rooms.put('/{hotels_id}/rooms/{room_id}', summary='Изменить всю комнату')
async def edit_full_room(hotels_id: int, room_id: int, room_data: RoomsADDRequest, db: DBDep):
    _room_data = RoomsADD(hotel_id=hotels_id, **room_data.model_dump())
    await db.rooms.edit(data=_room_data, id=int(room_id))
    await db.rooms_facilities.set_room_facilities(room_id=room_id, facilities_its=room_data.facilities_ids)
    await db.commit()
    return {'success': 'ok'}
    
@router_rooms.delete('/{hotels_id}/rooms/{room_id}', summary='Удалить комнату')
async def delete_room(hotels_id, room_id, db: DBDep):
    await db.rooms.delete(id=int(room_id), hotel_id=hotels_id)
    await db.commit()
    return {'success': 'ok'}
    
@router_rooms.patch('/{hotels_id}/rooms/{room_id}', summary='Изменить часть комнаты')
async def edit_full_room(hotels_id: int, 
                         room_id: int, 
                         room_data: RoomsPatchRequest, 
                         db: DBDep):
    _room_data_dict = room_data.model_dump(exclude_unset=True)
    _room_data = RoomsPatch(hotel_id=hotels_id, **_room_data_dict)
    await db.rooms.edit(_room_data, id=room_id, is_path=True, hotel_id=hotels_id)
    if "facilities_ids" in _room_data_dict:
        await db.rooms_facilities.set_room_facilities(room_id=room_id, facilities_its=_room_data_dict["facilities_ids"])
    await db.commit()
    return {'success': 'ok'}