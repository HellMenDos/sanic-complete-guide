from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass
class UserDTO:
    # DTO — транспортная структура данных между слоями.
    id: int
    name: str
    email: str


class UserService:
    def __init__(self) -> None:
        # In-memory "хранилище" для демо (вместо БД).
        self._users: dict[int, UserDTO] = {
            1: UserDTO(id=1, name="Alice", email="alice@example.com"),
            2: UserDTO(id=2, name="Bob", email="bob@example.com"),
        }

    def list_users(self) -> list[dict]:
        # Возвращаем сериализуемые dict для JSON-ответов.
        return [asdict(user) for user in self._users.values()]

    def get_user(self, user_id: int) -> dict | None:
        # None означает, что пользователь не найден.
        user = self._users.get(user_id)
        return asdict(user) if user else None

    def add_user(self, name: str, email: str) -> dict:
        # Простая генерация нового id по максимуму.
        new_id = max(self._users.keys(), default=0) + 1
        user = UserDTO(id=new_id, name=name, email=email)
        self._users[new_id] = user
        return asdict(user)
