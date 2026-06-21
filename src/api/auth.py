from fastapi import APIRouter, HTTPException, Response

from schemas.dependencies import DBDep, UserIdDep
from services.auth import AuthService
from src.repositories.users import UsersRepository
from src.database import session_maker
from src.schemas.users import UserRequestADD, UserADD, UserLogin

router_auth = APIRouter(prefix='/auth', tags=['Авторизация'])

@router_auth.post('/login', summary='Вход')
async def login_user(data: UserLogin, response: Response, db: DBDep):
    user_with_hash = await db.users.get_users_with_hash_pass(email=data.email)

    if not user_with_hash:
        raise HTTPException(401, 'Неправильный email')
    
    if not AuthService().verify_password(data.password, user_with_hash.hashed_password):
        raise HTTPException(401, 'Неправильный пароль') 
    
    access_token = AuthService().create_access_token({'user_id': user_with_hash.id})
    response.set_cookie("access_token", access_token)
    return {"access_token": access_token}
    

@router_auth.post('/register', summary='Регистрация пользователя')
async def register_user(
    data: UserRequestADD,
    db: DBDep,
):
    res = await db.users.get_one_or_none(login=data.login)
    if res is not None:
        raise HTTPException(400, "Пользователь с таким логином уже существует")
    
    res = await db.users.get_one_or_none(email=data.email)
    if res is not None:
        raise HTTPException(400, "Пользователь с такой почтой уже существует")
    
    hashed_password = AuthService().hash_password(data.password)
    new_user_data = UserADD(login=data.login, 
                            email=data.email, 
                            hashed_password=hashed_password)
    
    await db.users.add(new_user_data)
    await db.commit()
    return {'status': 'ok', 'data': data.login}
    
@router_auth.post('/logout', summary='Выйти')
async def logout(response: Response):
    response.delete_cookie(key='access_token')
    return {'success': 'Вы успешно вышли из аккаунта'}


@router_auth.get('/me')
async def get_me(
    user_id: UserIdDep,
    db: DBDep
):
    user = await db.users.get_one_or_none(id=user_id)
    return {'user': user}
    


    