from __future__ import annotations

import asyncio
import logging
from datetime import UTC, datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from aiogram import Bot
from aiogram.exceptions import TelegramForbiddenError

from french_bot.content.daily import build_lesson
from french_bot.database import Database
from french_bot.formatters import lesson_intro, lesson_word_cards, verb_card

logger = logging.getLogger(__name__)


async def send_scheduled_lesson(bot: Bot, chat_id: int, lesson_index: int) -> None:
    lesson = build_lesson(lesson_index)
    await bot.send_message(chat_id, lesson_intro(lesson))
    for verb in lesson.verbs:
        await bot.send_message(chat_id, verb_card(verb))
    for card in lesson_word_cards(lesson):
        await bot.send_message(chat_id, card)
    await bot.send_message(chat_id, "✅ Занятие закончено. Составьте 3 своих сообщения с новыми словами.")


async def scheduler_loop(bot: Bot, db: Database, poll_seconds: int) -> None:
    """Проверяет расписание; после перезапуска также отправляет пропущенный сегодня слот."""
    while True:
        try:
            now_utc = datetime.now(UTC)
            local_times = {}
            for timezone in await db.known_timezones():
                try:
                    local_now = now_utc.astimezone(ZoneInfo(timezone))
                except ZoneInfoNotFoundError:
                    logger.error("Неизвестный часовой пояс в БД: %s", timezone)
                    continue
                local_times[timezone] = (local_now.strftime("%H:%M"), local_now.date())

            for due in await db.due_schedules(local_times):
                timezone = await db.get_timezone(due.user_id)
                if timezone is None:
                    continue
                local_date = now_utc.astimezone(ZoneInfo(timezone)).date()
                try:
                    index = await db.next_lesson_index(due.user_id)
                    await send_scheduled_lesson(bot, due.chat_id, index)
                except TelegramForbiddenError:
                    logger.info("Пользователь %s заблокировал бота", due.user_id)
                    await db.mark_sent(due.schedule_id, local_date)
                except Exception:
                    logger.exception("Не удалось отправить занятие пользователю %s", due.user_id)
                else:
                    await db.mark_sent(due.schedule_id, local_date)
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Ошибка цикла расписания")
        await asyncio.sleep(poll_seconds)
