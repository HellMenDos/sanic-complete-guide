from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    app_name: str = os.getenv("APP_NAME", "Sanic Complete Guide")
    env: str = os.getenv("APP_ENV", "development")
    port: int = int(os.getenv("APP_PORT", "8000"))
    debug: bool = os.getenv("APP_DEBUG", "true").lower() == "true"


config = AppConfig()
