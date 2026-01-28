from uuid import UUID, uuid4
from typing import List
from app.models import User

class UserService:
    def __init__(self):
        self.users: List[User] = []

    def get_all(self) -> List[User]:
        return [u for u in self.users if u.is_active]

    def get_by_id(self, user_id: UUID) -> User | None:
        for user in self.users:
            if user.id == user_id and user.is_active:
                return user
        return None

    def create(self, name: str, email: str) -> User:
        user = User(
            id=uuid4(),
            name=name,
            email=email,
            is_active=True
        )
        self.users.append(user)
        return user

    def update(self, user_id: UUID, name: str, email: str) -> User | None:
        for user in self.users:
            if user.id == user_id and user.is_active:
                user.name = name
                user.email = email
                return user
        return None

    def delete(self, user_id: UUID) -> bool:
        for user in self.users:
            if user.id == user_id and user.is_active:
                user.is_active = False
                return True
        return False
