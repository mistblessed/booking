from sqlalchemy import insert, select
from pydantic import BaseModel, EmailStr

from repositories.base import BaseRepository
from src.models.users import UsersORM
from src.schemas.users import User, UserWithHash



class UsersRepository(BaseRepository):
    model = UsersORM
    schema = User

    async def get_users_with_hash_pass(self, email: EmailStr):
        quary = select(self.model).filter_by(email=email)
        result = await self.session.execute(quary)
        row = result.scalars().one_or_none()
        return UserWithHash.model_validate(row)
    
    


