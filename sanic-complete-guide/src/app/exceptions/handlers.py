from __future__ import annotations

from sanic import Request, json
from sanic.exceptions import SanicException


class AppValidationError(SanicException):
    # Кастомная ошибка для ошибок входных данных.
    status_code = 400


def register_exception_handlers(app) -> None:
    @app.exception(AppValidationError)
    async def handle_validation_error(request: Request, exc: AppValidationError):
        # Явный JSON-формат для предсказуемого API контракта.
        return json({"error": "validation_error", "message": str(exc)}, status=400)

    @app.exception(Exception)
    async def handle_unexpected_error(request: Request, exc: Exception):
        # Логируем stacktrace, но клиенту не раскрываем детали.
        request.app.ctx.logger.exception("Unhandled exception: %s", exc)
        return json({"error": "internal_server_error"}, status=500)
