"""Проверка токена и соединения с Telegram Bot API без запуска polling."""

import asyncio

from aiogram import Bot

from french_bot.config import Settings


async def main() -> None:
    settings = Settings.from_env()
    bot = Bot(settings.bot_token)
    try:
        account = await bot.get_me()
        print(f"Bot API OK: @{account.username}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
