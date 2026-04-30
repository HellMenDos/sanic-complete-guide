from __future__ import annotations

from sanic import Blueprint, Request, json

function_bp = Blueprint("function_views", url_prefix="/api")


@function_bp.get("/ping")
async def ping(request: Request):
    # Демонстрирует доступ к request-полям и значениям из middleware context.
    return json(
        {
            "message": "pong",
            "method": request.method,
            "headers": {"user-agent": request.headers.get("user-agent")},
            "request_id": request.ctx.request_id,
        }
    )


@function_bp.post("/inspect")
async def inspect_request(request: Request):
    # "Эхо" эндпоинт для изучения структуры входящего запроса.
    return json(
        {
            # request.args содержит query-параметры URL.
            "query_args": dict(request.args),
            # request.json — распарсенный JSON body.
            "json_body": request.json,
            # Для form-data читаем request.form (если пришла форма).
            "form": dict(request.form) if request.form else {},
            # Cookies доступны как dict-подобный объект.
            "cookies": dict(request.cookies),
        }
    )
