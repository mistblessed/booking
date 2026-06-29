from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from src.schemas.dependencies import DBDep
from src.schemas.facilities import FacilitiesAdd
from src.tasks.tasks import test_task


router_facilities = APIRouter(prefix='/facilities', tags=['Удобства'])

@router_facilities.get('', summary='Получить удобства')
@cache(expire=10)
async def get_facilities(db: DBDep):
    print('Иду в БД')
    return await db.facilities.get_all()

@router_facilities.post('', summary='Добавить удобство')
async def add_facilities(db: DBDep, data: FacilitiesAdd = Body()):
    result = await db.facilities.add(data)
    await db.commit()

    test_task.delay()
    
    return {'success': 'ok', 'data': result}
    