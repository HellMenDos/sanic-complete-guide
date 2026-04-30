from __future__ import annotations


def register_signal_handlers(app) -> None:
    @app.signal("user.created")
    async def on_user_created(message):
        # Сигналы позволяют разделить side-effects и HTTP-handler логику.
        app.ctx.metrics["user_created_signals"] += 1
        # kwargs содержат контекст, переданный в dispatch(..., context=...).
        app.ctx.logger.info("Signal user.created received payload=%s", message.kwargs)
