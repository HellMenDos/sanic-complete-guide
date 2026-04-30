from __future__ import annotations

from app.app import create_app
from app.config import config

# Создаем ASGI-приложение на уровне модуля (удобно для gunicorn/uvicorn и тестов).
app = create_app()

if __name__ == "__main__":
    # Локальный dev-запуск.
    app.run(host="0.0.0.0", port=config.port, debug=config.debug, auto_reload=config.debug)
