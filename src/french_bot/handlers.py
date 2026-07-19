from __future__ import annotations

import re
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from french_bot.config import Settings
from french_bot.content.daily import build_lesson
from french_bot.content.theory import TOPICS_BY_SLUG
from french_bot.database import Database
from french_bot.formatters import lesson_intro, lesson_word_cards, verb_card
from french_bot.keyboards import main_keyboard, schedule_keyboard, theory_keyboard

router = Router()
TIME_RE = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


class ScheduleForm(StatesGroup):
    waiting_for_time = State()


class TimezoneForm(StatesGroup):
    waiting_for_timezone = State()


async def send_lesson(message: Message, db: Database) -> None:
    if message.from_user is None:
        return
    index = await db.next_lesson_index(message.from_user.id)
    lesson = build_lesson(index)
    await message.answer(lesson_intro(lesson))
    for verb in lesson.verbs:
        await message.answer(verb_card(verb))
    for card in lesson_word_cards(lesson):
        await message.answer(card)
    await message.answer("✅ Занятие закончено. Попробуйте составить 3 своих сообщения с новыми словами.")


@router.message(CommandStart())
async def start(message: Message, db: Database, settings: Settings) -> None:
    if message.from_user is None:
        return
    created = await db.register_user(message.from_user.id, message.chat.id, settings.default_timezone)
    if created:
        await db.add_schedule(message.from_user.id, "09:00")
    await message.answer(
        "<b>Salut ! Я помогу учить живой французский.</b>\n\n"
        "📚 Каждый урок: слова, полные формы глаголов и разговорные примеры.\n"
        "📖 Теория: компактный курс до базы C1.\n"
        "🗓 Для нового пользователя включено занятие в 09:00; можно добавить сколько угодно слотов.\n\n"
        "Команды: /lesson, /theory, /schedule, /timezone, /help",
        reply_markup=main_keyboard(),
    )


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    await message.answer(
        "<b>Как пользоваться</b>\n\n"
        "/lesson — начать следующее занятие сейчас\n"
        "/theory — открыть темы теории\n"
        "/schedule — добавить или удалить время\n"
        "/timezone — изменить часовой пояс\n\n"
        "Для отмены ввода используйте /cancel.",
        reply_markup=main_keyboard(),
    )


@router.message(Command("cancel"))
async def cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Ввод отменён.", reply_markup=main_keyboard())


@router.message(Command("lesson"))
@router.message(F.text == "📚 Урок сейчас")
async def lesson_command(message: Message, db: Database, settings: Settings) -> None:
    if message.from_user is None:
        return
    await db.register_user(message.from_user.id, message.chat.id, settings.default_timezone)
    await send_lesson(message, db)


@router.message(Command("theory"))
@router.message(F.text == "📖 Теория")
async def theory_command(message: Message) -> None:
    await message.answer("📖 <b>Теоретический курс</b>\nВыберите тему:", reply_markup=theory_keyboard())


@router.callback_query(F.data.startswith("theory:"))
async def theory_topic(callback: CallbackQuery) -> None:
    slug = (callback.data or "").partition(":")[2]
    topic = TOPICS_BY_SLUG.get(slug)
    if topic and callback.message:
        await callback.message.answer(topic.text, reply_markup=theory_keyboard())
    await callback.answer()


async def show_schedule(message: Message, db: Database) -> None:
    if message.from_user is None:
        return
    schedules = await db.list_schedules(message.from_user.id)
    timezone = await db.get_timezone(message.from_user.id) or "не задан"
    listed = ", ".join(hhmm for _, hhmm in schedules) if schedules else "нет активных занятий"
    await message.answer(
        f"🗓 <b>Расписание</b>\nЧасовой пояс: <code>{timezone}</code>\nВремя: {listed}\n\n"
        "Нажмите на время с 🗑, чтобы удалить его.",
        reply_markup=schedule_keyboard(schedules),
    )


@router.message(Command("schedule"))
@router.message(F.text == "🗓 Расписание")
async def schedule_command(message: Message, db: Database, settings: Settings) -> None:
    if message.from_user is None:
        return
    await db.register_user(message.from_user.id, message.chat.id, settings.default_timezone)
    await show_schedule(message, db)


@router.callback_query(F.data == "schedule:add")
async def schedule_add(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ScheduleForm.waiting_for_time)
    if callback.message:
        await callback.message.answer("Введите время занятия в формате <code>HH:MM</code>, например <code>18:30</code>.")
    await callback.answer()


@router.message(ScheduleForm.waiting_for_time)
async def schedule_time_received(message: Message, state: FSMContext, db: Database) -> None:
    value = (message.text or "").strip()
    if not TIME_RE.fullmatch(value):
        await message.answer("Неверный формат. Введите время от <code>00:00</code> до <code>23:59</code>.")
        return
    if message.from_user is None:
        return
    added = await db.add_schedule(message.from_user.id, value)
    await state.clear()
    await message.answer("Время добавлено." if added else "Такое время уже есть.")
    await show_schedule(message, db)


@router.callback_query(F.data.startswith("schedule:remove:"))
async def schedule_remove(callback: CallbackQuery, db: Database) -> None:
    if callback.from_user is None:
        return
    try:
        schedule_id = int((callback.data or "").rsplit(":", 1)[1])
    except (ValueError, IndexError):
        await callback.answer("Некорректный слот", show_alert=True)
        return
    removed = await db.remove_schedule(callback.from_user.id, schedule_id)
    await callback.answer("Удалено" if removed else "Слот уже удалён")
    if callback.message:
        schedules = await db.list_schedules(callback.from_user.id)
        timezone = await db.get_timezone(callback.from_user.id) or "не задан"
        listed = ", ".join(hhmm for _, hhmm in schedules) if schedules else "нет активных занятий"
        await callback.message.edit_text(
            f"🗓 <b>Расписание</b>\nЧасовой пояс: <code>{timezone}</code>\nВремя: {listed}\n\n"
            "Нажмите на время с 🗑, чтобы удалить его.",
            reply_markup=schedule_keyboard(schedules),
        )


@router.message(Command("timezone"))
@router.message(F.text == "⚙️ Часовой пояс")
async def timezone_command(message: Message, state: FSMContext, db: Database) -> None:
    current = await db.get_timezone(message.from_user.id) if message.from_user else None
    await state.set_state(TimezoneForm.waiting_for_timezone)
    await message.answer(
        f"Текущий часовой пояс: <code>{current or 'не задан'}</code>.\n"
        "Введите IANA-зону, например <code>Europe/Paris</code>, <code>Europe/Kyiv</code> или <code>Europe/Moscow</code>."
    )


@router.message(TimezoneForm.waiting_for_timezone)
async def timezone_received(message: Message, state: FSMContext, db: Database) -> None:
    value = (message.text or "").strip()
    try:
        ZoneInfo(value)
    except (ZoneInfoNotFoundError, ValueError):
        await message.answer("Такой часовой пояс не найден. Пример правильного значения: <code>Europe/Paris</code>.")
        return
    if message.from_user is None:
        return
    await db.set_timezone(message.from_user.id, value)
    await state.clear()
    await message.answer(f"Часовой пояс изменён на <code>{value}</code>.", reply_markup=main_keyboard())


@router.message()
async def unknown_message(message: Message) -> None:
    await message.answer("Не понял сообщение. Выберите кнопку в меню или используйте /help.")
