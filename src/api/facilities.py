import json

from fastapi import APIRouter, Body

from src.init import redis_manager
from src.schemas.dependencies import DBDep
from src.schemas.facilities import FacilitiesAdd

router_facilities = APIRouter(prefix='/facilities', tags=['Удобства'])

@router_facilities.get('', summary='Получить удобства')
async def get_facilities(db: DBDep):
    facilities_from_cache = await redis_manager.get('facilities')
    print(facilities_from_cache)
    if not facilities_from_cache:
        facilities = await db.facilities.get_all()
        facilities_schemas: list[dict] = [f.model_dump() for f in facilities]
        facilities_json = json.dumps(facilities_schemas)
        await redis_manager.set('facilities', facilities_json, 30)

        return facilities
    else:
        facilities_dics = json.loads(facilities_from_cache)
        return facilities_dics

@router_facilities.post('', summary='Добавить удобство')
async def add_facilities(db: DBDep, data: FacilitiesAdd = Body()):
    result = await db.facilities.add(data)
    await db.commit()
    return {'success': 'ok', 'data': result}
    