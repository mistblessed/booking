from sqlalchemy import insert, select
from pydantic import EmailStr

from src.repositories.mappers.mappers import UserDataMapper
from src.repositories.base import BaseRepository
from src.models.users import UsersORM
from src.schemas.users import User, UserWithHash



class UsersRepository(BaseRepository):
    model = UsersORM
    mapper = UserDataMapper

    async def get_users_with_hash_pass(self, email: EmailStr):
        quary = select(self.model).filter_by(email=email)
        result = await self.session.execute(quary)
        row = result.scalars().one_or_none()
        return UserWithHash.model_validate(row)
    
    


