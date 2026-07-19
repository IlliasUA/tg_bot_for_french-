from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    database_path: Path
    default_timezone: str = "Europe/Paris"
    scheduler_poll_seconds: int = 20

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        token = os.getenv("BOT_TOKEN", "").strip()
        if not token:
            raise RuntimeError("BOT_TOKEN не задан. Скопируйте .env.example в .env.")
        return cls(
            bot_token=token,
            database_path=Path(os.getenv("DATABASE_PATH", "data/french_bot.db")),
            default_timezone=os.getenv("DEFAULT_TIMEZONE", "Europe/Paris"),
            scheduler_poll_seconds=max(5, int(os.getenv("SCHEDULER_POLL_SECONDS", "20"))),
        )
