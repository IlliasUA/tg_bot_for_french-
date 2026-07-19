from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TheoryTopic:
    slug: str
    title: str
    text: str


TOPICS = (
    TheoryTopic(
        "verbs",
        "Глаголы и времена",
        """<b>Глаголы: карта времён до C1</b>

<b>Présent</b> — факт, привычка и действие сейчас: <i>je bosse, tu sors ?</i> В речи <i>nous</i> почти всегда заменяют на <i>on</i>: <i>on y va</i>.

<b>Passé composé</b> — завершённое событие. Avoir + participe passé; с глаголами движения и возвратными — être: <i>elle est partie, on s'est parlé</i>. С être причастие согласуется с субъектом. С avoir — с прямым дополнением, только если оно стоит раньше: <i>les photos que j'ai prises</i>.

<b>Imparfait</b> — фон, привычка, длительное состояние: <i>quand j'étais petit…</i> Вместе: <i>je dormais quand tu as appelé</i>.

<b>Plus-que-parfait</b> — то, что уже произошло к моменту в прошлом: <i>j'avais déjà mangé</i>.

<b>Futur proche</b> (aller + infinitif) — намерение/ближайшее будущее: <i>je vais te rappeler</i>. В разговоре употребляется чаще futur simple. <b>Futur simple</b> — прогноз, обещание, более отдалённый план: <i>je serai là</i>. После <i>quand/dès que</i> французский ставит futur: <i>quand tu arriveras</i>.

<b>Conditionnel</b> — вежливость, гипотеза, неподтверждённая информация: <i>je voudrais…, on pourrait…, il serait parti</i>. Условие: <i>si + imparfait → conditionnel présent</i>; <i>si + plus-que-parfait → conditionnel passé</i>. Никогда не <i>si j'aurais</i>.

<b>Impératif</b>: <i>viens, allons-y, prenez</i>. Местоимения после глагола: <i>dis-moi, vas-y</i>; при отрицании перед ним: <i>ne me dis pas</i>.

<b>Живая речь:</b> <i>ne</i> часто исчезает: <i>j'sais pas, t'inquiète, j'ai rien vu</i>. Письменно и в официальной речи сохраняйте полную форму.""",
    ),
    TheoryTopic(
        "subjunctive",
        "Subjonctif",
        """<b>Subjonctif: необходимая база C1</b>

Он выражает не факт, а желание, эмоцию, оценку, сомнение или необходимость. Обычно появляется после <i>que</i>: <i>il faut que tu viennes</i>.

<b>Частые триггеры:</b> <i>il faut que, je veux que, bien que, pour que, avant que, à condition que, je doute que, je suis content que</i>. После уверенного <i>je pense que</i> — indicatif, после отрицания/вопроса возможен subjonctif: <i>je ne pense pas qu'il soit là</i>.

<b>Образование présent:</b> основа формы <i>ils</i> présent без -ent + <i>-e, -es, -e, -ions, -iez, -ent</i>. Важные формы: <i>être → sois/soyons; avoir → aie/ayons; aller → aille/allions; faire → fasse; pouvoir → puisse; savoir → sache; vouloir → veuille</i>.

<b>Subjonctif passé:</b> avoir/être в subjonctif + причастие: <i>je suis ravi que tu sois venue</i>.

В живой речи subjonctif реален и частотен: <i>faut qu'j'y aille</i>. После <i>après que</i> нормативно indicatif: <i>après qu'il est parti</i>. <i>Ne explétif</i> после <i>avant que, à moins que, de peur que</i> не является отрицанием: <i>avant qu'il ne parte</i>.""",
    ),
    TheoryTopic(
        "nouns",
        "Существительные",
        """<b>Существительные: род и число</b>

Род запоминайте вместе с артиклем: не <i>table</i>, а <i>une table</i>. Частые женские окончания: <i>-tion, -sion, -té, -ette, -ance</i>; мужские: <i>-age, -ment, -isme, -eau</i>. Исключений много: <i>une image, une eau</i>.

Обычно множественное число получает <i>-s</i>: <i>un ami → des amis</i>. Уже оканчивающиеся на <i>-s/-x/-z</i> не меняются. Часто <i>-al → -aux</i> (<i>journal → journaux</i>) и <i>-eau/-au/-eu → -x</i> (<i>jeux</i>), но есть исключения.

Артикль согласуется с родом и числом: <i>un/une/des; le/la/les</i>. После отрицания и количества обычно <i>de</i>: <i>j'ai pas de voiture; beaucoup de gens</i>. Но с être артикль сохраняется: <i>ce ne sont pas des excuses</i>.

Названия профессий всё чаще имеют женскую форму: <i>une autrice, une professeure</i>. В разговоре род часто слышен только по артиклю или прилагательному.

Разговорные слова имеют тот же грамматический род: <i>un mec, une meuf, un taf, une bouffe</i>.""",
    ),
    TheoryTopic(
        "adjectives",
        "Прилагательные",
        """<b>Прилагательные: согласование и позиция</b>

Прилагательное согласуется с существительным: обычно женский род <i>+e</i>, множественное <i>+s</i>: <i>un ami français / une amie française / des amies françaises</i>. Типовые изменения: <i>-f→-ve, -x→-se, -er→-ère, -el→-elle</i>. Формы <i>beau/bel/belle, nouveau/nouvel/nouvelle, vieux/vieil/vieille</i> нужно запомнить.

Большинство стоят после существительного. Частые короткие BAGS-прилагательные (красота, возраст, оценка, размер) — перед ним: <i>une belle soirée, un petit café</i>. Позиция может менять смысл: <i>un ancien collègue</i> — бывший коллега; <i>un meuble ancien</i> — старинная мебель.

При смешанной группе нормативно мужское множественное: <i>Paul et Marie sont contents</i>. Цвета из названий предметов часто неизменяемы: <i>des yeux marron</i>; составные цвета тоже: <i>des yeux bleu clair</i>.

Сравнение: <i>plus/moins/aussi… que</i>; <i>meilleur</i> — лучше как прилагательное, <i>mieux</i> — как наречие. Разговорные усилители: <i>super sympa, trop bien, grave intéressant</i>. <i>Trop</i> часто значит просто «очень».""",
    ),
    TheoryTopic(
        "adverbs",
        "Наречия",
        """<b>Наречия</b>

Они неизменяемы. Многие образуются от женской формы прилагательного + <i>-ment</i>: <i>franche → franchement</i>. Особые: <i>bon → bien, mauvais → mal, gentil → gentiment</i>.

Короткие наречия обычно стоят после спрягаемого глагола: <i>je comprends bien</i>. В составном времени <i>bien, mal, déjà, beaucoup</i> часто между вспомогательным глаголом и причастием: <i>j'ai bien compris</i>. Длинные могут стоять после всей группы.

Отрицание: <i>ne… pas/plus/jamais/rien/personne</i>. В разговоре <i>ne</i> опускают: <i>j'ai jamais dit ça</i>. Не переносите это в формальное письмо.

Живые маркеры речи: <i>franchement</i> (честно), <i>en fait</i> (на самом деле), <i>du coup</i> (в итоге/поэтому), <i>genre</i> (типа), <i>grave</i> (реально), <i>carrément</i> (совершенно/ещё бы). Не перегружайте ими каждую фразу.""",
    ),
    TheoryTopic(
        "pronouns",
        "Местоимения",
        """<b>Местоимения в живой речи</b>

Порядок перед глаголом: <i>me/te/se/nous/vous → le/la/les → lui/leur → y → en</i>: <i>je le lui donne; j'en veux; on y va</i>. В passé composé они остаются перед вспомогательным: <i>je lui ai parlé</i>.

<i>Y</i> заменяет место или <i>à + вещь</i>; <i>en</i> — <i>de + вещь</i> или количество: <i>t'y vas ? j'en ai deux</i>. Людей обычно заменяют ударными: <i>je pense à elle</i>.

<i>On</i> в разговоре означает «мы», но глагол всегда в 3-м лице ед. числа: <i>on est prêts ?</i> Прилагательное по смыслу может быть множественным.

Ударные формы <i>moi, toi, lui, elle, nous, vous, eux, elles</i>: после предлога, для контраста и короткого ответа — <i>avec toi; moi, j'aime bien; et toi ?</i>. Удвоение темы естественно: <i>Marie, je l'ai vue hier</i>.""",
    ),
    TheoryTopic(
        "prepositions",
        "Предлоги",
        """<b>Предлоги</b>

Место: <i>à Paris, en France/Italie, au Canada, aux États-Unis</i>; происхождение: <i>de Paris, de France, du Canada, des États-Unis</i>. Транспорт: <i>en voiture/train</i>, но <i>à pied/vélo</i>.

Время: <i>depuis</i> — действие всё ещё длится (<i>j'habite ici depuis deux ans</i>); <i>pendant</i> — длительность завершённого/ограниченного периода; <i>il y a</i> — тому назад; <i>dans</i> — через; <i>pour</i> — запланированная длительность.

Глагольное управление надо учить блоками: <i>essayer de, arrêter de, décider de; commencer à, arriver à, penser à</i>. Без предлога: <i>attendre quelqu'un, chercher quelque chose, écouter quelqu'un</i>.

Перед инфинитивом субъект тот же: <i>je t'appelle avant de partir</i>. Если субъект другой — <i>avant que + subjonctif</i>: <i>avant que tu partes</i>.""",
    ),
    TheoryTopic(
        "conjunctions",
        "Союзы и связки",
        """<b>Союзы и связки до C1</b>

Причина: <i>parce que</i> — обычный ответ; <i>puisque</i> — причина очевидна собеседникам; <i>comme</i> — причина в начале; <i>vu que</i> — разговорное «учитывая что».

Следствие: <i>donc, alors, du coup</i> (разговорное), <i>si bien que</i>. Противопоставление: <i>mais, pourtant, alors que, tandis que</i>. Уступка: <i>même si + indicatif</i>, но <i>bien que/quoique + subjonctif</i>.

Цель: <i>pour + infinitif</i> при одном субъекте; <i>pour que + subjonctif</i> при разных. Условие: <i>si</i>, <i>à condition que + subjonctif</i>, <i>au cas où + conditionnel</i>.

Чтобы звучать естественно: <i>bref</i> (короче), <i>enfin</i> (ну/наконец), <i>en fait</i> (вообще-то), <i>quand même</i> (всё-таки), <i>par contre</i> (зато/однако). В формальной речи заменяйте <i>du coup</i> на <i>donc/par conséquent</i>.""",
    ),
    TheoryTopic(
        "chat",
        "Чаты и сокращения",
        """<b>Французский в переписке</b>

Частые сокращения: <i>jsp</i> = je sais pas; <i>jpp</i> = j'en peux plus; <i>mdr</i> = mort de rire; <i>ptdr</i> = pété de rire; <i>tkt</i> = t'inquiète; <i>stp/svp</i>; <i>pk/pq</i> = pourquoi; <i>pcq/psk</i> = parce que; <i>bcp</i> = beaucoup; <i>qqn/qqch</i> = quelqu'un/quelque chose; <i>rdv</i> = rendez-vous; <i>msg</i> = message; <i>à+</i> = à plus.

Фонетическая запись: <i>chuis</i> = je suis, <i>chépa</i> = je sais pas, <i>t'es où ?</i>, <i>y a</i> = il y a. Она передаёт речь, но выглядит очень неформально.

Полезные сообщения: <i>ça te dit qu'on se voie ?</i> — хочешь встретиться?; <i>bien rentrée ?</i> — хорошо добралась?; <i>je te laisse, on se capte plus tard</i> — я побежал, свяжемся позже; <i>désolé, j'avais pas vu ton msg</i> — извини, не видел сообщение.

Тон важнее идеальной грамматики: короткая реплика без приветствия может казаться сухой. Смягчайте <i>coucou, ça va ?, stp, merci :)</i>. Не используйте чат-сокращения в письме работодателю, преподавателю или незнакомому человеку.""",
    ),
)

TOPICS_BY_SLUG = {topic.slug: topic for topic in TOPICS}
