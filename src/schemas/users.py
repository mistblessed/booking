from pydantic import BaseModel, ConfigDict


class UserRequestADD(BaseModel):
    login: str
    email: str
    password: str


class UserADD(BaseModel):
    login: str
    email: str
    hashed_password: str


class UserLogin(BaseModel):
    email: str
    password: str


class UserWithHash(BaseModel):
    id: int
    email: str
    hashed_password: str

    model_config = ConfigDict(from_attributes=True)


class User(BaseModel):
    id: int
    email: str
    login: str

    model_config = ConfigDict(from_attributes=True)


class UserWithHashPass(User):
    id: int
