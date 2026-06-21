from fastapi import APIRouter, Body

from src.schemas.rooms import RoomsADD
from schemas.dependencies import DBDep

router_rooms = APIRouter(prefix='/hotels', tags=['Комнаты'])

@router_rooms.get('/{hotel_id}/rooms', 
                  summary='Получить все номера отеля')
async def get_all_rooms(hotel_id: int, 
                        db: DBDep):
    rooms_data = await db.rooms.get_all(hotel_id=hotel_id)
    return {'data': rooms_data}
    
@router_rooms.get('/{hotels_id}/rooms/{rooms_id}', 
                  summary="Получить конкретный номер")
async def get_one_room(hotels_id: int, 
                       rooms_id: int, 
                       db: DBDep):
    room_data = await db.rooms.get_one_or_none(id=rooms_id, hotel_id=hotels_id)
    return {'data': room_data}
    
@router_rooms.post('/{hotels_id}/rooms', summary="Добавить комнату")
async def add_room(hotels_id, db: DBDep, room_data: RoomsADD = Body()):
    return_data = await db.rooms.add(hotel_id=hotels_id, data=room_data)
    await db.commit()
    return {'success': 'ok', 'data': return_data}
    
@router_rooms.put('/{hotels_id}/rooms/{room_id}', summary='Изменить всю комнату')
async def edit_full_room(hotels_id, room_id, room_data: RoomsADD, db: DBDep):
    try:
        await db.rooms.edit(data=room_data, id=int(room_id), hotel_id=hotels_id)
        await db.commit()
        return {'success': 'ok'}
    except:
        return {'error': 'Комнаты не существует'}
    
@router_rooms.delete('/{hotels_id}/rooms/{room_id}', summary='Удалить комнату')
async def delete_room(hotels_id, room_id, db: DBDep):
    await db.rooms.delete(id=int(room_id), hotel_id=hotels_id)
    await db.commit()
    return {'success': 'ok'}
    
@router_rooms.patch('/{hotels_id}/rooms/{room_id}', summary='Изменить всю комнату')
async def edit_full_room(hotels_id, room_id, room_data: RoomsADD, db: DBDep):
    await db.rooms.edit(data=room_data, is_path=True, id=int(room_id), hotel_id=hotels_id)
    await db.commit()
    return {'success': 'ok'}