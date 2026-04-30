from __future__ import annotations

import asyncio


async def ticker_task(app) -> None:
    # Бесконечный фоновый цикл; в реальных задачах добавляют graceful stop.
    while True:
        await asyncio.sleep(5)
        # Имитируем фоновую работу обновлением счетчика.
        app.ctx.metrics["events_processed"] += 1
        app.ctx.logger.info("Background task tick. events_processed=%s", app.ctx.metrics["events_processed"])
