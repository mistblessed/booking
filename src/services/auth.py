from fastapi import HTTPException, Response
from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash
import jwt

from schemas.users import UserADD, UserLogin, UserRequestADD
from src.services.base import BaseService
from src.config import settings


class AuthService(BaseService):
    password_hash = PasswordHash.recommended()

    def create_access_token(self, data: dict) -> str:
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(
            to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
        )
        return encoded_jwt

    def hash_password(self, password: str) -> str:
        return self.password_hash.hash(password)

    def verify_password(self, plain_password, hashed_password) -> bool:
        return self.password_hash.verify(plain_password, hashed_password)

    def decode_token(self, token: str) -> dict:
        try:
            return jwt.decode(
                token, settings.JWT_SECRET_KEY, algorithms=settings.JWT_ALGORITHM
            )
        except jwt.exceptions.DecodeError:
            raise HTTPException(401, "Неверный токен")
        
    async def login_user(self, data: UserLogin, response: Response):
        user_with_hash = await self.db.users.get_users_with_hash_pass(email=data.email)

        if not user_with_hash:
            raise HTTPException(401, "Неправильный email")

        if not AuthService().verify_password(data.password, user_with_hash.hashed_password):
            raise HTTPException(401, "Неправильный пароль")

        access_token = AuthService().create_access_token({"user_id": user_with_hash.id})
        response.set_cookie("access_token", access_token)

        return access_token
    
    async def register_user(self, data: UserRequestADD):
        res = await self.db.users.get_one_or_none(login=data.login)
        if res is not None:
            raise HTTPException(400, "Пользователь с таким логином уже существует")

        res = await self.db.users.get_one_or_none(email=data.email)
        if res is not None:
            raise HTTPException(400, "Пользователь с такой почтой уже существует")

        hashed_password = AuthService().hash_password(data.password)
        new_user_data = UserADD(
            login=data.login, email=data.email, hashed_password=hashed_password
        )

        await self.db.users.add(new_user_data)
        await self.db.commit()
        return data.login
    
    async def logout(self, response: Response):
        response.delete_cookie(key="access_token")
        
