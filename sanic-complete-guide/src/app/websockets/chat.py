from __future__ import annotations

from sanic import Blueprint

ws_bp = Blueprint("ws", url_prefix="/ws")


@ws_bp.websocket("/echo")
async def echo_socket(_request, ws):
    # Небольшой "handshake" ответ после подключения.
    await ws.send("connected")
    while True:
        # recv() ждет сообщение от клиента и не блокирует event loop.
        data = await ws.recv()
        # Отправляем эхо-ответ для демонстрации двустороннего канала.
        await ws.send(f"echo:{data}")
