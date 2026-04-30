from __future__ import annotations

import logging

from sanic import Sanic, json
from sanic_ext import Extend

from app.api.router import register_blueprints
from app.config import config
from app.exceptions.handlers import register_exception_handlers
from app.middlewares.request_context import register_middlewares
from app.signals.handlers import register_signal_handlers
from app.tasks.background import ticker_task


def create_app() -> Sanic:
    # Фабрика приложения: удобно для тестов и разных конфигураций окружения.
    app = Sanic("sanic-complete-guide")

    # Базовые runtime-настройки сервера и OpenAPI.
    app.config.FALLBACK_ERROR_FORMAT = "json"
    app.config.OAS = True
    app.config.OAS_UI_DEFAULT = "swagger"
    app.config.REQUEST_MAX_SIZE = 10_000_000
    app.config.KEEP_ALIVE_TIMEOUT = 15

    # Конфигурируем единый логгер приложения.
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )
    app.ctx.logger = logging.getLogger(config.app_name)
    # Простые in-memory метрики для демонстрации health/signals/tasks.
    app.ctx.metrics = {"events_processed": 0, "user_created_signals": 0}

    # Подключаем расширения sanic-ext (Swagger/OpenAPI и доп. tooling).
    Extend(app)

    # Регистрируем "кросс-срезы" до роутов: middleware/errors/signals.
    register_middlewares(app)
    register_exception_handlers(app)
    register_signal_handlers(app)
    # Затем подключаем все HTTP/WS blueprints.
    register_blueprints(app)

    @app.get("/")
    async def root(_request):
        return json(
            {
                "app": config.app_name,
                "env": config.env,
                "docs": "/docs",
                "openapi": "/docs/openapi.json",
            }
        )

    @app.main_process_start
    async def startup(_app):
        # Запускаем фоновые задачи на старте основного процесса.
        _app.add_task(ticker_task(_app), name="ticker-task")
        _app.ctx.logger.info("Application startup complete")

    @app.main_process_stop
    async def shutdown(_app):
        # Здесь обычно закрывают внешние ресурсы (БД, Redis, брокеры).
        _app.ctx.logger.info("Application shutdown complete")

    return app
