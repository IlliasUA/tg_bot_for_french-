from pathlib import Path

import pytest

from french_bot.database import Database


@pytest.mark.asyncio
async def test_user_schedule_and_lesson_counter(tmp_path: Path) -> None:
    db = Database(tmp_path / "test.db")
    await db.initialize()
    assert await db.register_user(1, 10, "Europe/Paris") is True
    assert await db.register_user(1, 11, "Europe/Paris") is False
    assert await db.add_schedule(1, "09:00") is True
    assert await db.add_schedule(1, "09:00") is False
    assert await db.list_schedules(1) == [(1, "09:00")]
    assert await db.next_lesson_index(1) == 0
    assert await db.next_lesson_index(1) == 1
