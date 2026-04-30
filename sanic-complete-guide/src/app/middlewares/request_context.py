from __future__ import annotations

import time
import uuid

from sanic import Request
from sanic.response import HTTPResponse


def register_middlewares(app) -> None:
    @app.middleware("request")
    async def attach_context(request: Request):
        # Генерируем request-id для трассировки запроса по логам/сервисам.
        request.ctx.request_id = str(uuid.uuid4())
        # Точка старта нужна для измерения latency в response middleware.
        request.ctx.started_at = time.perf_counter()
        request.app.ctx.logger.info("Incoming %s %s", request.method, request.path)

    @app.middleware("response")
    async def attach_response_headers(request: Request, response: HTTPResponse):
        # Считаем длительность обработки и отдаем клиенту в заголовках.
        elapsed_ms = (time.perf_counter() - request.ctx.started_at) * 1000
        response.headers["X-Request-ID"] = request.ctx.request_id
        response.headers["X-Process-Time-ms"] = f"{elapsed_ms:.2f}"
