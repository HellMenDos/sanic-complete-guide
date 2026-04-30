from __future__ import annotations

from sanic import Blueprint, json

health_bp = Blueprint("health", url_prefix="/health")


@health_bp.get("/live")
async def liveness(_request):
    # Liveness отвечает на вопрос: "процесс вообще жив?"
    return json({"status": "ok", "check": "liveness"})


@health_bp.get("/ready")
async def readiness(request):
    # Readiness показывает готовность обслуживать трафик.
    queue_size = request.app.ctx.metrics.get("events_processed", 0)
    return json({"status": "ok", "check": "readiness", "events_processed": queue_size})
