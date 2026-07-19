from zoneinfo import ZoneInfo

from french_bot.content.daily import build_lesson
from french_bot.content.theory import TOPICS, TOPICS_BY_SLUG
from french_bot.formatters import lesson_word_cards, verb_card


def test_lesson_has_required_number_of_items() -> None:
    lesson = build_lesson(0)
    assert len(lesson.verbs) == 5
    assert len(lesson.adjectives) == 5
    assert len(lesson.nouns) == 5
    assert len(lesson.adverbs) == 2
    assert len(lesson.abbreviations) == 5


def test_each_verb_contains_all_requested_forms() -> None:
    required = {
        "Présent",
        "Futur proche",
        "Futur simple",
        "Passé composé",
        "Imparfait",
        "Conditionnel présent",
        "Participe présent",
    }
    for verb in build_lesson(1).verbs:
        assert set(verb.forms) == required
        assert len(verb.examples) >= 2


def test_messages_fit_telegram_limit() -> None:
    lesson = build_lesson(0)
    messages = [verb_card(verb) for verb in lesson.verbs]
    messages.extend(lesson_word_cards(lesson))
    assert max(map(len, messages)) < 4096


def test_theory_menu_has_required_topics() -> None:
    required = {"verbs", "subjunctive", "nouns", "adjectives", "adverbs", "prepositions", "conjunctions", "chat"}
    assert required <= set(TOPICS_BY_SLUG)
    assert all(len(topic.text) < 4096 for topic in TOPICS)


def test_lessons_rotate() -> None:
    first = build_lesson(0)
    second = build_lesson(1)
    assert first.verbs != second.verbs
    assert first.nouns != second.nouns


def test_default_timezone_is_available() -> None:
    assert ZoneInfo("Europe/Paris").key == "Europe/Paris"
