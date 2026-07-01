import asyncio
import json
from unittest import mock

mock.patch("fastapi_cache.decorator.cache", lambda *args, **kwargs: lambda f: f).start()

from fastapi import Request, Response
import pytest
from httpx import AsyncClient, ASGITransport

from src.schemas.dependencies import get_db
from src.schemas.rooms import RoomsADD
from src.schemas.hotels import HotelAdd
from src.database import Base
from src.models import *
from src.database import engine_null_pool
from src.config import settings
from src.main import app
from src.utils.db_manager import DBManager
from src.database import session_maker_nullpull


async def get_db_null_pull():
    async with DBManager(session_factory=session_maker_nullpull) as db:
        yield db
app.dependency_overrides[get_db] = get_db_null_pull

@pytest.fixture(scope="function")
async def db():
    async for db in get_db_null_pull():
        yield db

@pytest.fixture(scope="module")
async def db_module():
    async for db_module in get_db_null_pull():
        yield db_module


@pytest.fixture(scope="session", autouse=True)
async def setup_database():
    assert settings.MODE == "TEST"

    async with engine_null_pool.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    with open("tests/mock_hotels.json", 'r', encoding="utf-8") as f:
        hotels_json_data = json.load(f)

    with open("tests/mock_rooms.json", 'r', encoding="utf-8") as f:
        rooms_json_data = json.load(f)
    
    hotels = [HotelAdd.model_validate(hotel) for hotel in hotels_json_data]
    rooms = [RoomsADD.model_validate(room) for room in rooms_json_data]

    async with DBManager(session_factory=session_maker_nullpull) as db_:
        await db_.hotels.add_bulk(hotels)
        await db_.rooms.add_bulk(rooms)
        await db_.commit()

@pytest.fixture(scope="session")
async def ac():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac


@pytest.fixture(scope="session", autouse=True)
async def register_user(ac, setup_database):
    await ac.post("/auth/register",
                    json={
                        "login": "testuser",
                        "email": "123@gmail.com",
                        "password": "123123"
                    }
                    )
        
@pytest.fixture(scope="session")
async def authenticated_ac(ac, register_user):
    await ac.post("/auth/login",
                  json={
                      "email":"123@gmail.com",
                      "password":"123123",
                  })
    cookies = ac.cookies
    assert cookies

    assert 'access_token' in cookies
    yield ac


