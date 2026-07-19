from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup

from french_bot.content.theory import TOPICS


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📚 Урок сейчас"), KeyboardButton(text="📖 Теория")],
            [KeyboardButton(text="🗓 Расписание"), KeyboardButton(text="⚙️ Часовой пояс")],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите раздел",
    )


def theory_keyboard() -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=topic.title, callback_data=f"theory:{topic.slug}")]
        for topic in TOPICS
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def schedule_keyboard(schedules: list[tuple[int, str]]) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=f"🗑 {hhmm}", callback_data=f"schedule:remove:{schedule_id}")]
        for schedule_id, hhmm in schedules
    ]
    rows.append([InlineKeyboardButton(text="➕ Добавить время", callback_data="schedule:add")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
