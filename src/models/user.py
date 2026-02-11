from beanie import Document, PydanticObjectId
from pydantic import BaseModel

class User(Document):
    username: str
    password: str

    class Settings:
        name = 'users'

class UserWithoutPassword(BaseModel):
    id: PydanticObjectId
    username: str