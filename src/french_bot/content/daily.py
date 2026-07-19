from __future__ import annotations

from dataclasses import dataclass
from itertools import cycle, islice


@dataclass(frozen=True, slots=True)
class Verb:
    infinitive: str
    meaning: str
    forms: dict[str, str]
    examples: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Word:
    french: str
    meaning: str
    rule: str
    examples: tuple[str, ...]


def _verb(
    infinitive: str, meaning: str, present: str, futur_proche: str, futur_simple: str,
    passe_compose: str, imparfait: str, conditionnel: str, participe_present: str,
    *examples: str,
) -> Verb:
    return Verb(
        infinitive,
        meaning,
        {
            "Présent": present,
            "Futur proche": futur_proche,
            "Futur simple": futur_simple,
            "Passé composé": passe_compose,
            "Imparfait": imparfait,
            "Conditionnel présent": conditionnel,
            "Participe présent": participe_present,
        },
        tuple(examples),
    )


VERBS = (
    _verb(
        "être", "быть", "suis, es, est, sommes, êtes, sont",
        "vais/vas/va/allons/allez/vont être", "serai, seras, sera, serons, serez, seront",
        "ai/as/a/avons/avez/ont été", "étais, étais, était, étions, étiez, étaient",
        "serais, serais, serait, serions, seriez, seraient", "étant",
        "T'es dispo ce soir ? — Ты свободен сегодня вечером?",
        "Ce serait cool de se revoir. — Было бы здорово снова увидеться.",
    ),
    _verb(
        "avoir", "иметь", "ai, as, a, avons, avez, ont",
        "vais/vas/va/allons/allez/vont avoir", "aurai, auras, aura, aurons, aurez, auront",
        "ai/as/a/avons/avez/ont eu", "avais, avais, avait, avions, aviez, avaient",
        "aurais, aurais, aurait, aurions, auriez, auraient", "ayant",
        "J'ai grave faim. — Я жутко голоден.",
        "T'aurais cinq minutes ? — У тебя найдётся пять минут?",
    ),
    _verb(
        "aller", "идти, ехать", "vais, vas, va, allons, allez, vont",
        "vais/vas/va/allons/allez/vont aller", "irai, iras, ira, irons, irez, iront",
        "suis/es/est/sommes/êtes/sont allé·e·s", "allais, allais, allait, allions, alliez, allaient",
        "irais, irais, irait, irions, iriez, iraient", "allant",
        "Ça va ? — Как дела?", "On va boire un verre ? — Пойдём выпьем?",
    ),
    _verb(
        "faire", "делать", "fais, fais, fait, faisons, faites, font",
        "vais/vas/va/allons/allez/vont faire", "ferai, feras, fera, ferons, ferez, feront",
        "ai/as/a/avons/avez/ont fait", "faisais, faisais, faisait, faisions, faisiez, faisaient",
        "ferais, ferais, ferait, ferions, feriez, feraient", "faisant",
        "Tu fais quoi dans la vie ? — Чем ты занимаешься?",
        "Ça me ferait plaisir. — Мне было бы приятно.",
    ),
    _verb(
        "pouvoir", "мочь", "peux, peux, peut, pouvons, pouvez, peuvent",
        "vais/vas/va/allons/allez/vont pouvoir", "pourrai, pourras, pourra, pourrons, pourrez, pourront",
        "ai/as/a/avons/avez/ont pu", "pouvais, pouvais, pouvait, pouvions, pouviez, pouvaient",
        "pourrais, pourrais, pourrait, pourrions, pourriez, pourraient", "pouvant",
        "Tu peux me rappeler ? — Можешь мне перезвонить?",
        "On pourrait se voir demain. — Мы могли бы увидеться завтра.",
    ),
    _verb(
        "vouloir", "хотеть", "veux, veux, veut, voulons, voulez, veulent",
        "vais/vas/va/allons/allez/vont vouloir", "voudrai, voudras, voudra, voudrons, voudrez, voudront",
        "ai/as/a/avons/avez/ont voulu", "voulais, voulais, voulait, voulions, vouliez, voulaient",
        "voudrais, voudrais, voudrait, voudrions, voudriez, voudraient", "voulant",
        "Je voulais juste prendre de tes nouvelles. — Я просто хотел узнать, как ты.",
        "Tu voudrais qu'on se revoie ? — Ты хотела бы встретиться снова?",
    ),
    _verb(
        "devoir", "быть должным", "dois, dois, doit, devons, devez, doivent",
        "vais/vas/va/allons/allez/vont devoir", "devrai, devras, devra, devrons, devrez, devront",
        "ai/as/a/avons/avez/ont dû", "devais, devais, devait, devions, deviez, devaient",
        "devrais, devrais, devrait, devrions, devriez, devraient", "devant",
        "Je dois filer. — Мне пора бежать.", "Tu devrais lui écrire. — Тебе стоило бы ей написать.",
    ),
    _verb(
        "prendre", "брать", "prends, prends, prend, prenons, prenez, prennent",
        "vais/vas/va/allons/allez/vont prendre", "prendrai, prendras, prendra, prendrons, prendrez, prendront",
        "ai/as/a/avons/avez/ont pris", "prenais, prenais, prenait, prenions, preniez, prenaient",
        "prendrais, prendrais, prendrait, prendrions, prendriez, prendraient", "prenant",
        "On prend un café ? — Выпьем кофе?", "Je te prends au mot. — Ловлю тебя на слове.",
    ),
    _verb(
        "venir", "приходить", "viens, viens, vient, venons, venez, viennent",
        "vais/vas/va/allons/allez/vont venir", "viendrai, viendras, viendra, viendrons, viendrez, viendront",
        "suis/es/est/sommes/êtes/sont venu·e·s", "venais, venais, venait, venions, veniez, venaient",
        "viendrais, viendrais, viendrait, viendrions, viendriez, viendraient", "venant",
        "Tu viens avec nous ? — Ты с нами?", "Je viens de rentrer. — Я только что вернулся.",
    ),
    _verb(
        "parler", "говорить", "parle, parles, parle, parlons, parlez, parlent",
        "vais/vas/va/allons/allez/vont parler", "parlerai, parleras, parlera, parlerons, parlerez, parleront",
        "ai/as/a/avons/avez/ont parlé", "parlais, parlais, parlait, parlions, parliez, parlaient",
        "parlerais, parlerais, parlerait, parlerions, parleriez, parleraient", "parlant",
        "On peut parler deux minutes ? — Можем поговорить пару минут?",
        "Je te parle franchement. — Я говорю с тобой честно.",
    ),
)

ADJECTIVES = (
    Word("beau / bel / belle / beaux / belles", "красивый", "bel перед гласной/немым h: un bel homme.", ("T'as un beau sourire. — У тебя красивая улыбка.",)),
    Word("nouveau / nouvel / nouvelle / nouveaux / nouvelles", "новый", "nouvel перед гласной/немым h.", ("J'ai un nouveau taf. — У меня новая работа.",)),
    Word("sympa", "приятный, классный", "Разговорное; обычно неизменно в роде, во множественном числе часто sympas.", ("Elle est super sympa. — Она очень приятная.",)),
    Word("marrant / marrante / marrants / marrantes", "забавный", "Женский род: +e; множественное: +s.", ("Ce mec est trop marrant. — Этот парень очень смешной.",)),
    Word("sérieux / sérieuse / sérieux / sérieuses", "серьёзный", "-eux → -euse в женском роде.", ("Tu es sérieux, là ? — Ты сейчас серьёзно?",)),
    Word("gentil / gentille / gentils / gentilles", "милый, добрый", "Удваивается l в женском роде.", ("C'est gentil de m'avoir appelé. — Мило, что ты позвонил.",)),
    Word("fou / folle / fous / folles", "сумасшедший", "Особая форма женского рода folle.", ("Cette soirée était folle ! — Вечеринка была безумной!",)),
    Word("content / contente / contents / contentes", "довольный", "Обычные окончания +e, +s.", ("Je suis content de te voir. — Рад тебя видеть.",)),
    Word("chelou", "мутный, странный", "Верлан от louche; в разговорной речи часто неизменно.", ("Ce message est un peu chelou. — Сообщение какое-то странное.",)),
    Word("canon", "очень привлекательный", "Разговорное; часто неизменно: elle est canon, ils sont canon/canons.", ("Je te trouve canon. — Я считаю тебя очень привлекательной.",)),
)

NOUNS = (
    Word("un pote / une pote", "друг / подруга", "Одна форма; род показывает артикль. Мн. ч.: des potes.", ("Je sors avec des potes. — Я гуляю с друзьями.",)),
    Word("un mec", "парень, мужик", "Мужской род; мн. ч. des mecs.", ("C'est qui, ce mec ? — Кто этот парень?",)),
    Word("une meuf", "девушка (верлан)", "Женский род; мн. ч. des meufs. Очень разговорное.", ("J'ai rencontré une meuf sympa. — Я познакомился с приятной девушкой.",)),
    Word("un taf", "работа", "Мужской род; обычно ед. число, разговорное.", ("J'ai beaucoup de taf. — У меня много работы.",)),
    Word("une soirée", "вечеринка, вечер", "Женский род; мн. ч. des soirées.", ("La soirée était top. — Вечеринка была отличной.",)),
    Word("un rendez-vous", "встреча, свидание", "Мужской род; написание не меняется во мн. числе.", ("J'ai un rendez-vous ce soir. — У меня сегодня свидание.",)),
    Word("un message", "сообщение", "Несмотря на -e, мужской род; des messages.", ("Laisse-moi un message. — Оставь мне сообщение.",)),
    Word("une voix", "голос", "Женский род; форма во мн. числе не меняется: des voix.", ("J'aime bien ta voix. — Мне нравится твой голос.",)),
    Word("un verre", "стакан; выпивка", "Мужской род; des verres.", ("On va boire un verre ? — Пойдём выпьем?",)),
    Word("un truc", "штука, дело, что-то", "Мужской род; универсальное разговорное слово, des trucs.", ("J'ai un truc à te dire. — Мне нужно кое-что тебе сказать.",)),
)

ADVERBS = (
    Word("grave", "очень, реально", "В разговорной речи усиливает оценку; неизменно.", ("C'est grave bien ! — Это реально круто!",)),
    Word("franchement", "честно говоря", "Часто стоит в начале реплики; образовано от franche + -ment.", ("Franchement, tu me plais. — Честно, ты мне нравишься.",)),
    Word("carrément", "полностью; ещё бы", "Самостоятельный ответ означает решительное согласие.", ("Tu viens ? — Carrément ! — Придёшь? — Ещё бы!",)),
    Word("vite fait", "быстренько; слегка", "Разговорное наречное выражение.", ("On s'appelle vite fait ? — Быстренько созвонимся?",)),
)

ABBREVIATIONS = (
    Word("jsp", "je sais pas — не знаю", "Только неформальная переписка.", ("jsp, on verra demain — не знаю, завтра увидим",)),
    Word("mdr", "mort de rire — очень смешно", "Французский аналог lol.", ("mdr t'es sérieux ? — ахаха, ты серьёзно?",)),
    Word("ptdr", "pété de rire — умираю со смеху", "Сильнее, чем mdr; очень неформально.", ("ptdr cette photo — ору с этой фотки",)),
    Word("tkt", "t'inquiète — не переживай", "Иногда tkt pas.", ("tkt je gère — не волнуйся, я разберусь",)),
    Word("stp / svp", "s'il te plaît / s'il vous plaît", "stp — на «ты», svp — вежливо/мн. число.", ("appelle-moi stp — позвони мне, пожалуйста",)),
    Word("pk / pq", "pourquoi — почему", "Оба варианта обычны в чатах.", ("pk tu réponds pas ? — почему не отвечаешь?",)),
    Word("pcq / psk", "parce que — потому что", "Фонетические сокращения.", ("pcq j'avais pas le temps — потому что не было времени",)),
    Word("d'acc", "d'accord — ладно", "Неформальное, но не грубое.", ("d'acc à ce soir — ладно, до вечера",)),
    Word("bcp", "beaucoup — много", "Нейтральное чат-сокращение.", ("merci bcp — большое спасибо",)),
    Word("à+ / a+", "à plus — до скорого", "Прощание в сообщении.", ("je file, à+ — я побежал, до скорого",)),
)


@dataclass(frozen=True, slots=True)
class Lesson:
    number: int
    verbs: tuple[Verb, ...]
    adjectives: tuple[Word, ...]
    nouns: tuple[Word, ...]
    adverbs: tuple[Word, ...]
    abbreviations: tuple[Word, ...]


def _rotating(items: tuple, start: int, count: int) -> tuple:
    iterator = cycle(items)
    return tuple(islice(iterator, start % len(items), start % len(items) + count))


def build_lesson(index: int) -> Lesson:
    """Собирает стабильный урок; наборы циклически смещаются между занятиями."""
    return Lesson(
        number=index + 1,
        verbs=_rotating(VERBS, index * 5, 5),
        adjectives=_rotating(ADJECTIVES, index * 5, 5),
        nouns=_rotating(NOUNS, index * 5, 5),
        adverbs=_rotating(ADVERBS, index * 2, 2),
        abbreviations=_rotating(ABBREVIATIONS, index * 5, 5),
    )
