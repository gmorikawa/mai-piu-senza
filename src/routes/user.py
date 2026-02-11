from shared.types.entity import ID
from fastapi import APIRouter, HTTPException, status

from models.user import User, UserWithoutPassword

from services.user import UserService

router = APIRouter(prefix="/users", tags=["users"])
service = UserService()

@router.get("/")
async def get_users() -> list[UserWithoutPassword]:
    return await service.get_all()


@router.get("/{user_id}")
async def get_user(user_id: ID) -> UserWithoutPassword:
    user = await service.get_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user: User) -> UserWithoutPassword:
    return await service.create(user)


@router.put("/{user_id}")
async def update_user(user_id: ID, data: User) -> UserWithoutPassword:
    user = await service.update(user_id, data)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: ID):
    deleted = await service.delete(user_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return None
