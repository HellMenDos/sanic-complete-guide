from __future__ import annotations

from sanic import Blueprint, Request, json
from sanic.views import HTTPMethodView

from app.di.container import container
from app.exceptions.handlers import AppValidationError
from app.validation.schemas import validate_create_user

cbv_bp = Blueprint("class_views", url_prefix="/api/users")


class UsersView(HTTPMethodView):
    # GET /api/users/ — список пользователей.
    async def get(self, _request: Request):
        return json({"items": container.user_service.list_users()})

    # POST /api/users/ — создание пользователя через DI-сервис.
    async def post(self, request: Request):
        try:
            # Валидация входного payload (ручной пример без pydantic).
            payload = validate_create_user(request.json or {})
        except ValueError as exc:
            # Нормализуем ошибку в доменный тип, который знает exception handler.
            raise AppValidationError(str(exc)) from exc

        user = container.user_service.add_user(name=payload.name, email=payload.email)
        # Публикуем доменный сигнал после успешного создания.
        await request.app.dispatch("user.created", context={"user_id": user["id"]})
        return json(user, status=201)


class UserByIdView(HTTPMethodView):
    # GET /api/users/<id> — получение пользователя по идентификатору.
    async def get(self, _request: Request, user_id: int):
        user = container.user_service.get_user(user_id)
        if not user:
            return json({"error": "not_found"}, status=404)
        return json(user)


cbv_bp.add_route(UsersView.as_view(), "/")
cbv_bp.add_route(UserByIdView.as_view(), "/<user_id:int>")
