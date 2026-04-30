from __future__ import annotations

from app.services.user_service import UserService


class Container:
    def __init__(self) -> None:
        # Здесь собираем зависимости приложения в одном месте.
        self.user_service = UserService()


# Глобальный контейнер для простого примера DI.
container = Container()
