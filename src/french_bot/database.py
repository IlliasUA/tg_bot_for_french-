from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

import aiosqlite


@dataclass(frozen=True, slots=True)
class DueSchedule:
    schedule_id: int
    user_id: int
    chat_id: int
    lesson_index: int


class Database:
    def __init__(self, path: Path) -> None:
        self.path = path

    async def initialize(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        async with aiosqlite.connect(self.path) as db:
            await db.executescript(
                """
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    chat_id INTEGER NOT NULL,
                    timezone TEXT NOT NULL,
                    lesson_index INTEGER NOT NULL DEFAULT 0,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                CREATE TABLE IF NOT EXISTS schedules (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
                    time_hhmm TEXT NOT NULL,
                    last_sent_date TEXT,
                    UNIQUE(user_id, time_hhmm)
                );
                CREATE INDEX IF NOT EXISTS idx_schedules_user ON schedules(user_id);
                """
            )
            await db.commit()

    async def register_user(self, user_id: int, chat_id: int, timezone: str) -> bool:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(
                """
                INSERT OR IGNORE INTO users(user_id, chat_id, timezone) VALUES (?, ?, ?)
                """,
                (user_id, chat_id, timezone),
            )
            created = cursor.rowcount > 0
            await db.execute("UPDATE users SET chat_id = ? WHERE user_id = ?", (chat_id, user_id))
            await db.commit()
            return created

    async def get_timezone(self, user_id: int) -> str | None:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute("SELECT timezone FROM users WHERE user_id = ?", (user_id,))
            row = await cursor.fetchone()
            return str(row[0]) if row else None

    async def set_timezone(self, user_id: int, timezone: str) -> None:
        async with aiosqlite.connect(self.path) as db:
            await db.execute("UPDATE users SET timezone = ? WHERE user_id = ?", (timezone, user_id))
            await db.commit()

    async def add_schedule(self, user_id: int, time_hhmm: str) -> bool:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(
                "INSERT OR IGNORE INTO schedules(user_id, time_hhmm) VALUES (?, ?)",
                (user_id, time_hhmm),
            )
            await db.commit()
            return cursor.rowcount > 0

    async def remove_schedule(self, user_id: int, schedule_id: int) -> bool:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(
                "DELETE FROM schedules WHERE id = ? AND user_id = ?", (schedule_id, user_id)
            )
            await db.commit()
            return cursor.rowcount > 0

    async def list_schedules(self, user_id: int) -> list[tuple[int, str]]:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(
                "SELECT id, time_hhmm FROM schedules WHERE user_id = ? ORDER BY time_hhmm",
                (user_id,),
            )
            return [(int(row[0]), str(row[1])) for row in await cursor.fetchall()]

    async def due_schedules(self, local_times: dict[str, tuple[str, date]]) -> list[DueSchedule]:
        """Возвращает слоты, срок которых наступил в их часовом поясе."""
        if not local_times:
            return []
        conditions: list[str] = []
        params: list[str] = []
        for timezone, (hhmm, local_date) in local_times.items():
            conditions.append("(u.timezone = ? AND s.time_hhmm <= ? AND COALESCE(s.last_sent_date, '') != ?)")
            params.extend((timezone, hhmm, local_date.isoformat()))
        query = f"""
            SELECT s.id, u.user_id, u.chat_id, u.lesson_index
            FROM schedules s JOIN users u ON u.user_id = s.user_id
            WHERE {' OR '.join(conditions)}
            ORDER BY s.id
        """
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute(query, params)
            return [DueSchedule(*map(int, row)) for row in await cursor.fetchall()]

    async def known_timezones(self) -> set[str]:
        async with aiosqlite.connect(self.path) as db:
            cursor = await db.execute("SELECT DISTINCT timezone FROM users")
            return {str(row[0]) for row in await cursor.fetchall()}

    async def next_lesson_index(self, user_id: int) -> int:
        async with aiosqlite.connect(self.path) as db:
            await db.execute("BEGIN IMMEDIATE")
            cursor = await db.execute("SELECT lesson_index FROM users WHERE user_id = ?", (user_id,))
            row = await cursor.fetchone()
            if row is None:
                raise LookupError(f"Пользователь {user_id} не зарегистрирован")
            index = int(row[0])
            await db.execute(
                "UPDATE users SET lesson_index = lesson_index + 1 WHERE user_id = ?", (user_id,)
            )
            await db.commit()
            return index

    async def mark_sent(self, schedule_id: int, sent_date: date) -> None:
        async with aiosqlite.connect(self.path) as db:
            await db.execute(
                "UPDATE schedules SET last_sent_date = ? WHERE id = ?",
                (sent_date.isoformat(), schedule_id),
            )
            await db.commit()
