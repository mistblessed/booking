from fastapi import APIRouter, Body

from src.schemas.dependencies import DBDep
from src.schemas.facilities import FacilitiesAdd

router_facilities = APIRouter(prefix='/facilities', tags=['Удобства'])

@router_facilities.get('', summary='Получить удобства')
async def get_facilities(db: DBDep):
    return await db.facilities.get_all()

@router_facilities.post('', summary='Добавить удобство')
async def add_facilities(db: DBDep, data: FacilitiesAdd = Body()):
    result = await db.facilities.add(data)
    await db.commit()
    return {'success': 'ok', 'data': result}
    