from __future__ import annotations

from app.api.views.class_views import cbv_bp
from app.api.views.function_views import function_bp
from app.monitoring.health import health_bp
from app.websockets.chat import ws_bp


def register_blueprints(app) -> None:
    # Регистрация blueprints: HTTP API, health и websocket endpoints.
    app.blueprint(function_bp)
    app.blueprint(cbv_bp)
    app.blueprint(health_bp)
    app.blueprint(ws_bp)
