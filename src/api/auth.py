from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, HTTPException, Response
from pwdlib import PasswordHash
import jwt

from src.repositories.users import UsersRepository
from src.database import session_maker
from src.schemas.users import UserRequestADD, UserADD, UserLogin
from src.config import settings

router_auth = APIRouter(prefix='/auth', tags=['Авторизация'])

password_hash = PasswordHash.recommended()


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

@router_auth.post('/login', summary='Вход')
async def login_user(data: UserLogin, response: Response):
    async with session_maker() as session:
        user_with_hash = await UsersRepository(session).get_users_with_hash_pass(email=data.email)
        if not user_with_hash:
            raise HTTPException(401, 'Неправильный email')
        
        if not verify_password(data.password, user_with_hash.hashed_password):
            raise HTTPException(401, 'Неправильный пароль')
        
        access_token = create_access_token({'user_id': user_with_hash.id})
        response.set_cookie("access_token", access_token)
        return {"access_token": access_token}
    

@router_auth.post('/register')
async def register_user(
    data: UserRequestADD, 
):
    async with session_maker() as session:
        res = await UsersRepository(session).get_one_or_none(login=data.login)
        if res is not None:
            raise HTTPException(400, "Пользователь с таким логином уже существует")
        
        res = await UsersRepository(session).get_one_or_none(email=data.email)
        if res is not None:
            raise HTTPException(400, "Пользователь с такой почтой уже существует")
        
        hashed_password = password_hash.hash(data.password)
        new_user_data = UserADD(login=data.login, 
                                email=data.email, 
                                hashed_password=hashed_password)
        
        await UsersRepository(session).add(new_user_data)
        await session.commit()
        return {'status': 'ok', 'data': data.login}
    


    