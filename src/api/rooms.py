from datetime import date

from fastapi import APIRouter, Body, Query
from fastapi_cache.decorator import cache

from src.services.rooms import RoomService
from src.schemas.rooms import RoomsADDRequest, RoomsPatchRequest
from src.schemas.dependencies import DBDep

router_rooms = APIRouter(prefix="/hotels", tags=["Комнаты"])


@router_rooms.get("/{hotel_id}/rooms", summary="Получить все номера отеля")
@cache(expire=20)
async def get_all_rooms(
    hotel_id: int,
    db: DBDep,
    date_from: date = Query(examples={"example": {"value": "2026-06-20"}}),
    date_to: date = Query(examples={"example": {"value": "2026-06-28"}}),
):
    rooms_data = await RoomService(db).get_filtered_by_time(hotel_id, date_from, date_to)
    return {"data": rooms_data}


@router_rooms.get("/{hotels_id}/rooms/{rooms_id}", summary="Получить конкретный номер")
@cache(expire=20)
async def get_one_room(hotels_id: int, rooms_id: int, db: DBDep):
    room_data = await RoomService(db).get_one_room(hotels_id, rooms_id)
    return {"data": room_data}


@router_rooms.post("/{hotels_id}/rooms", summary="Добавить комнату")
async def add_room(hotels_id, db: DBDep, room_data: RoomsADDRequest = Body()):
    room = await RoomService(db).add_room(hotels_id, room_data)
    return {"success": "ok", "data": room}


@router_rooms.put("/{hotels_id}/rooms/{room_id}", summary="Изменить всю комнату")
async def edit_full_room(hotels_id: int, room_id: int, room_data: RoomsADDRequest, db: DBDep):
    await RoomService(db).edit_full_room(hotels_id, room_id, room_data)
    return {"success": "ok"}


@router_rooms.delete("/{hotels_id}/rooms/{room_id}", summary="Удалить комнату")
async def delete_room(hotels_id, room_id, db: DBDep):
    await RoomService(db).edit_full_room(hotels_id, room_id)
    return {"success": "ok"}


@router_rooms.patch("/{hotels_id}/rooms/{room_id}", summary="Изменить часть комнаты")
async def edit_part_room(
    hotels_id: int, room_id: int, room_data: RoomsPatchRequest, db: DBDep
):
    await RoomService(db).edit_part_room(hotels_id, room_id, room_data)
    return {"success": "ok"}
