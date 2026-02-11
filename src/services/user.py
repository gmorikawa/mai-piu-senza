from shared.types.entity import ID

from models.user import User

class UserService:
    async def get_all(self):
        return await User.find_all().to_list()

    async def get_by_id(self, user_id: ID):
        return await User.get(user_id)

    async def create(self, data: User):
        new_user = User(
            username=data.username,
            password=data.password,
        )

        return await new_user.create()

    async def update(self, user_id: ID, data: User):
        user = await User.get(user_id)
        if user is None:
            return None

        update_data = data.model_dump(exclude_unset=True)
        if update_data:
            for field, value in update_data.items():
                setattr(user, field, value)
            await user.save()

        return user

    async def delete(self, user_id: ID):
        user = await User.get(user_id)
        if user is None:
            return None

        await user.delete()
        return True