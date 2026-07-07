from fastapi import APIRouter, Response

from schemas.dependencies import DBDep, UserIdDep
from services.auth import AuthService
from src.schemas.users import UserRequestADD, UserLogin

router_auth = APIRouter(prefix="/auth", tags=["Авторизация"])


@router_auth.post("/login", summary="Вход")
async def login_user(data: UserLogin, response: Response, db: DBDep):
    access_token = await AuthService(db).login_user(data, response)
    return {"access_token": access_token}


@router_auth.post("/register", summary="Регистрация пользователя")
async def register_user(data: UserRequestADD, db: DBDep,):
    login = await AuthService(db).register_user(data)
    return {"status": "ok", "data": login}


@router_auth.post("/logout", summary="Выйти")
async def logout(response: Response):
    await AuthService().logout(response)
    return {"success": "Вы успешно вышли из аккаунта"}


@router_auth.get("/me")
async def get_me(user_id: UserIdDep, db: DBDep):
    user = await db.users.get_one_or_none(id=user_id)
    return {"user": user}
