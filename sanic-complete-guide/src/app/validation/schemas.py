from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CreateUserPayload:
    # Нормализованные поля, которые уже прошли базовую проверку.
    name: str
    email: str


def validate_create_user(payload: dict) -> CreateUserPayload:
    # Берем сырые данные из входного JSON payload.
    name = payload.get("name")
    email = payload.get("email")

    # Минимальная валидация имени, чтобы исключить пустые значения.
    if not isinstance(name, str) or len(name.strip()) < 2:
        raise ValueError("name must be a non-empty string with at least 2 chars")

    # Базовая проверка email; в проде лучше использовать более строгий валидатор.
    if not isinstance(email, str) or "@" not in email:
        raise ValueError("email must be a valid email string")

    # Возвращаем типизированную структуру для дальнейшей бизнес-логики.
    return CreateUserPayload(name=name.strip(), email=email.strip())
