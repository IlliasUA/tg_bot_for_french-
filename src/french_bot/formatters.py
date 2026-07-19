from __future__ import annotations

from html import escape

from french_bot.content.daily import Lesson, Verb, Word


def lesson_intro(lesson: Lesson) -> str:
    return (
        f"🇫🇷 <b>Занятие №{lesson.number}</b>\n\n"
        "Сегодня: 5 глаголов, 5 прилагательных, 5 существительных, "
        "2 наречия и 5 сокращений. Сначала — глаголы отдельными карточками."
    )


def verb_card(verb: Verb) -> str:
    lines = [f"🔹 <b>{escape(verb.infinitive)}</b> — {escape(verb.meaning)}"]
    for tense, forms in verb.forms.items():
        lines.append(f"\n<b>{escape(tense)}:</b> {escape(forms)}")
    lines.append("\n<b>В живой речи:</b>")
    lines.extend(f"• {escape(example)}" for example in verb.examples)
    return "\n".join(lines)


def _word_block(item: Word) -> str:
    examples = "\n".join(f"  • {escape(example)}" for example in item.examples)
    return (
        f"<b>{escape(item.french)}</b> — {escape(item.meaning)}\n"
        f"  ↳ {escape(item.rule)}\n{examples}"
    )


def words_card(title: str, items: tuple[Word, ...]) -> str:
    return f"{title}\n\n" + "\n\n".join(_word_block(item) for item in items)


def lesson_word_cards(lesson: Lesson) -> tuple[str, ...]:
    return (
        words_card("🟣 <b>5 прилагательных</b>", lesson.adjectives),
        words_card("🟢 <b>5 существительных</b>", lesson.nouns),
        words_card("🟠 <b>2 наречия</b>", lesson.adverbs),
        words_card("💬 <b>5 сокращений для переписки</b>", lesson.abbreviations),
    )
