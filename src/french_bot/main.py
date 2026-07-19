from __future__ import annotations

import asyncio
import contextlib
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from french_bot.config import Settings
from french_bot.database import Database
from french_bot.handlers import router
from french_bot.scheduler import scheduler_loop


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    settings = Settings.from_env()
    db = Database(settings.database_path)
    await db.initialize()

    bot = Bot(settings.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dispatcher = Dispatcher()
    dispatcher.include_router(router)
    scheduler_task = asyncio.create_task(
        scheduler_loop(bot, db, settings.scheduler_poll_seconds), name="lesson-scheduler"
    )
    try:
        await bot.delete_webhook(drop_pending_updates=False)
        await bot.set_my_commands(
            [
                BotCommand(command="start", description="Главное меню"),
                BotCommand(command="lesson", description="Начать урок сейчас"),
                BotCommand(command="theory", description="Открыть теорию"),
                BotCommand(command="schedule", description="Настроить расписание"),
                BotCommand(command="timezone", description="Изменить часовой пояс"),
                BotCommand(command="help", description="Помощь"),
                BotCommand(command="cancel", description="Отменить ввод"),
            ]
        )
        await dispatcher.start_polling(bot, db=db, settings=settings)
    finally:
        scheduler_task.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await scheduler_task
        await bot.session.close()


def run() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    run()
