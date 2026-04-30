# Полный пример по Sanic

Готовый учебный проект, который покрывает:
- обычные function-based views
- Class Based Views (`HTTPMethodView`)
- request/response, headers, middleware
- websocket
- background tasks
- signals
- auto-documentation (OpenAPI + Swagger UI)
- validation
- DI (через простой container)
- health monitor endpoints
- configuration и logger
- exception handlers
- тестирование

## 1) Установка

```bash
cd sanic-complete-guide
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
pip install -r requirements.txt
cp .env.example .env
```

## 2) Запуск приложения

```bash
python -m app.main
```

После запуска:
- приложение: `http://localhost:8000`
- docs (Swagger UI): `http://localhost:8000/docs`
- OpenAPI JSON: `http://localhost:8000/docs/openapi.json`

## 3) Структура проекта

```text
sanic-complete-guide/
  src/app/
    app.py                  # сборка приложения
    main.py                 # точка входа
    config.py               # конфигурация из env
    api/
      router.py
      views/
        function_views.py   # обычные роуты
        class_views.py      # CBV
    middlewares/request_context.py
    websockets/chat.py
    tasks/background.py
    signals/handlers.py
    validation/schemas.py
    di/container.py
    services/user_service.py
    monitoring/health.py
    exceptions/handlers.py
  tests/test_api.py
```

## 4) Что и где смотреть

- **Function-based views:** `GET /api/ping`, `POST /api/inspect` в `function_views.py`
- **Class-based views:** `GET/POST /api/users/`, `GET /api/users/<id>` в `class_views.py`
- **Request/Response:** чтение query/body/cookies, JSON-ответы, status codes
- **Middleware:** request-id, время обработки и кастомные headers
- **WebSocket:** `ws://localhost:8000/ws/echo`
- **Background Task:** `ticker_task` обновляет метрики каждые 5 секунд
- **Signals:** при создании пользователя вызывается `user.created`
- **Validation:** ручная схема `validate_create_user`
- **DI:** сервисы живут в `container`, доступны в handlers
- **Health Monitor:** `GET /health/live`, `GET /health/ready`
- **Configuration:** env в `config.py`, app config в `app.py`
- **Logger:** `app.ctx.logger` + structured format
- **Exceptions:** `AppValidationError` + global handler
- **Auto Docs:** `sanic-ext` + `OAS=True`

## 5) Примеры запросов

```bash
curl -s http://localhost:8000/api/ping | jq
curl -s -X POST http://localhost:8000/api/inspect \
  -H "Content-Type: application/json" \
  -d '{"hello":"world"}' | jq

curl -s http://localhost:8000/api/users/ | jq
curl -s -X POST http://localhost:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Charlie","email":"charlie@example.com"}' | jq
curl -s http://localhost:8000/api/users/3 | jq
```

## 6) WebSocket пример

Можно проверить через `websocat`:

```bash
websocat ws://localhost:8000/ws/echo
```

Сервер сначала отправит `connected`, далее будет отвечать `echo:<message>`.

## 7) Запуск тестов

```bash
pytest -q
```

Тесты покрывают:
- ping и middleware headers
- validation error
- создание и получение пользователя
- health endpoints

## 8) Что можно добавить дальше

- auth (JWT/session)
- database слой (SQLAlchemy)
- rate limiting
- production deployment (gunicorn/uvicorn workers)
- tracing/metrics (Prometheus + OpenTelemetry)
