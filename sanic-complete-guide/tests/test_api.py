from __future__ import annotations

import pytest

from app.app import create_app


@pytest.fixture
def app():
    # Для каждого теста создаем свежий экземпляр приложения.
    return create_app()


@pytest.mark.asyncio
async def test_ping_endpoint(app):
    # Проверяем базовый endpoint + middleware headers.
    request, response = await app.asgi_client.get("/api/ping")
    assert request
    assert response.status == 200
    assert response.json["message"] == "pong"
    assert "request_id" in response.json
    assert "X-Request-ID" in response.headers


@pytest.mark.asyncio
async def test_create_user_validation_error(app):
    # Неверный payload должен возвращать controlled validation error.
    _request, response = await app.asgi_client.post("/api/users/", json={"name": "A", "email": "bad-email"})
    assert response.status == 400
    assert response.json["error"] == "validation_error"


@pytest.mark.asyncio
async def test_create_and_get_user(app):
    # Сквозной happy-path: создать пользователя, затем получить по id.
    _request, create_response = await app.asgi_client.post(
        "/api/users/", json={"name": "Charlie", "email": "charlie@example.com"}
    )
    assert create_response.status == 201
    created_id = create_response.json["id"]

    _request, get_response = await app.asgi_client.get(f"/api/users/{created_id}")
    assert get_response.status == 200
    assert get_response.json["email"] == "charlie@example.com"


@pytest.mark.asyncio
async def test_health_endpoints(app):
    # Health endpoints важны для k8s/lb проверок.
    _request, live = await app.asgi_client.get("/health/live")
    _request, ready = await app.asgi_client.get("/health/ready")
    assert live.status == 200
    assert ready.status == 200
    assert live.json["check"] == "liveness"
    assert ready.json["check"] == "readiness"
