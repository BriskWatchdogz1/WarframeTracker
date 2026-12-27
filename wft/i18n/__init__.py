"""The language of the tracker's own interface: a small catalogue of texts.

The English text in the source is the key; the texts of another language are
in its catalogue `wft/i18n/<code>.py` (TEXTS and PLURALS), imported when that
language is activated. Where a text or a whole catalogue is missing the English
one appears. What else differs between the languages - the plural rule, numbers,
dates, quotation marks, Qt's own translation - is in `DESCRIPTIONS`, one entry
per language. Which names the game's
things have is a different question with its own answer (`wft.gamelang`,
`db.GameNames`); nothing here translates a name of the game.

    t("Saved {n} rows to {path}.", n=3, path=path)   translated now, for the interface
    tn("{n} relic", "{n} relics", n)                 the same with a plural
    msg("not found at {path}", path=path)            one text for two readers, see `Text`
    msgn(one, other, n)                              the same with a plural
    N_("Playing")                                    a constant, translated where shown
    figure(2.5, ".1f"), grouped(4585), quoted(word)  a number or a word on its own
    dated("2026-10-14 12:00"), dated(moment, time=True)  a date, in the language's order
    fill(TEMPLATE, path=path)                        a constant with placeholders, filled
    read_back(stored, TEMPLATES)                     the `Text` of an English line kept in the database
    shown(value)                                     the interface's words for a `Text`

The key is always written out at the call (`tests/test_i18n.py` collects them
from the source). `context` tells two meanings of one English word apart.

The interface's language is chosen once, at the start (`configure`): the pages
are built once and the overlay is a process of its own. Until then, and in
everything that never calls it (`wf doctor`, `wf report`, the command line),
it is English. No Qt here, and nothing outside the standard library.
"""
from __future__ import annotations

import datetime
import importlib
import os
import re
import string
from collections.abc import Callable
from dataclasses import dataclass
from functools import lru_cache


def _one(n) -> int:
    """2 forms: the singular for 1 alone."""
    return 0 if n == 1 else 1


def _none_or_one(n) -> int:
    """2 forms: the singular for 0 and 1."""
    return 0 if n in (0, 1) else 1


def _polish(n) -> int:
    """3 forms, as gettext has them: 1; 2 to 4 but not 12 to 14; the rest."""
    if n == 1:
        return 0
    return 1 if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else 2


@dataclass(frozen=True)
class Language:
    """What the catalogue needs to know about a language besides its texts."""

    name: str                       # in itself, as the list in Settings shows it
    plural: Callable[[int], int]    # n -> the index of the plural form
    forms: int                      # how many plural forms a catalogue gives
    thousands: str
    decimal: str
    date: str | None                # None: as stored, "2026-10-14"
    quotes: tuple[str, str] | None  # None: as `repr` writes a string
    qt: str                         # Qt's own translation; "" for none
    groups: bool = True             # a whole number gets the thousands mark
    untried: bool = False           # translated by machine, not proofread
    capitals: tuple = ()            # (small, capital) where `str.upper` errs


DESCRIPTIONS = {
    "en": Language("English", _one, 2, ",", ".", None, None, "", groups=False),
    "de": Language("Deutsch", _one, 2, ".", ",", "{day}.{month}.{year}",
                   ("\u201e", "\u201c"), "de"),
    "fr": Language("Fran\u00e7ais", _none_or_one, 2, "\u202f", ",",
                   "{day}/{month}/{year}", ("\u00ab\u00a0", "\u00a0\u00bb"), "fr",
                   untried=True),
    "es": Language("Espa\u00f1ol", _one, 2, ".", ",", "{day}/{month}/{year}",
                   ("\u201c", "\u201d"), "es", untried=True),
    "it": Language("Italiano", _one, 2, ".", ",", "{day}/{month}/{year}",
                   ("\u201c", "\u201d"), "it", untried=True),
    "pt": Language("Portugu\u00eas", _one, 2, ".", ",", "{day}/{month}/{year}",
                   ("\u201c", "\u201d"), "pt_BR", untried=True),
    "pl": Language("Polski", _polish, 3, "\u00a0", ",", "{day}.{month}.{year}",
                   ("\u201e", "\u201d"), "pl", untried=True),
    "tr": Language("T\u00fcrk\u00e7e", _one, 2, ".", ",", "{day}.{month}.{year}",
                   ("\u201c", "\u201d"), "tr", untried=True,
                   capitals=(("i", "\u0130"), ("\u0131", "I"))),
}
LANGUAGES = tuple(DESCRIPTIONS)
DEFAULT = "en"
AUTO = "auto"
#: Each language's name in itself.
NAMES = {code: language.name for code, language in DESCRIPTIONS.items()}
#: The languages a user can get. A translation in the making stays out of this
#: until the whole interface has its texts; the variable below selects it.
RELEASED = LANGUAGES
#: Wins over the setting and may name a language that is not released: for the
#: tests and for the work on a translation.
ENVIRONMENT = "WFT_UI_LANGUAGE"

_active = DEFAULT


def system_language() -> str:
    """The two-letter code of the language the system is set to, "" for none.

    As gettext reads it: `LC_ALL`, `LC_MESSAGES`, `LANG`, and unless that says
    "no language" (C, POSIX), the first entry of `LANGUAGE`.
    """
    locale = next((os.environ[name] for name in ("LC_ALL", "LC_MESSAGES", "LANG")
                   if os.environ.get(name)), "")
    if not locale or locale.split(".")[0] in ("C", "POSIX"):
        return ""
    preferred = os.environ.get("LANGUAGE", "").split(":")[0]
    return (preferred or locale).split(".")[0].split("_")[0].split("@")[0].lower()


def choice(setting: str | None) -> tuple[str, str]:
    """The interface's language for the setting `interface.language`, and what
    decided it: "variable", "setting", "system" or "default" (the system's
    language is none of the released ones). `wft.uilang` has the words."""
    forced = os.environ.get(ENVIRONMENT, "").strip().lower()
    if forced in LANGUAGES:
        return forced, "variable"
    chosen = str(setting or AUTO).strip().lower()
    if chosen in RELEASED:
        return chosen, "setting"
    system = "" if chosen in LANGUAGES else system_language()
    if system in RELEASED:
        return system, "system"
    return DEFAULT, "default"


def resolve(setting: str | None) -> str:
    """The interface's language for the setting `interface.language`."""
    return choice(setting)[0]


@lru_cache(maxsize=None)
def catalogue(code: str) -> tuple[dict, dict]:
    """(TEXTS, PLURALS) of a language's catalogue; empty without one."""
    name = f"{__name__}.{code}"
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError as exc:
        if exc.name != name:
            raise
        return {}, {}
    return module.TEXTS, module.PLURALS


def activate(language: str) -> None:
    global _active
    _active = language if language in LANGUAGES else DEFAULT
    if _active != DEFAULT:
        catalogue(_active)


def configure(cfg) -> str:
    """Choose the language for this run of the interface."""
    activate(resolve(cfg.get("interface.language", AUTO)))
    return _active


def active() -> str:
    return _active


def _language() -> Language:
    return DESCRIPTIONS[_active]


def _template(one: str, other: str | None, n, context: str | None) -> str:
    """The template in the active language."""
    english = one if other is None or n == 1 else other
    if _active == DEFAULT:
        return english
    texts, plurals = catalogue(_active)
    if other is None:
        return texts.get(one if context is None else (context, one), english)
    forms = plurals.get((one, other) if context is None else (context, one, other))
    if forms is None:
        return english
    index = _language().plural(n)
    # A catalogue in the making may still lack a form.
    return forms[index] if index < len(forms) else english


def _fill(template: str, fallback: str, values: dict) -> str:
    if not values:
        return template
    try:
        return template.format(**values)
    except (KeyError, IndexError, ValueError):
        # A broken translation must not break the page.
        return fallback.format(**values)


#: Placeholders that hold a place or a size in pixels, written without the
#: thousands mark in every language.
UNGROUPED = frozenset({"width", "height", "full_width", "full_height", "w", "h",
                       "x", "y", "gap", "band_y", "band_height"})


class _Grouped(int):
    """A whole number that writes itself with the thousands mark, where the
    template asks for no format of its own."""

    def __format__(self, spec: str) -> str:
        if spec:
            return int.__format__(int(self), spec)
        return int.__format__(int(self), ",").replace(",", _language().thousands)


def _value(key: str, value):
    """What a placeholder gets in the active language."""
    if _language().groups and type(value) is int and key not in UNGROUPED:
        return _Grouped(value)
    return shown(value)


def _words(one: str, other: str | None, n, context: str | None, values: dict) -> str:
    """The finished text in the active language."""
    if other is not None:
        values = {"n": n, **values}
    return _fill(_template(one, other, n, context),
                 one if other is None or n == 1 else other,
                 {key: _value(key, value) for key, value in values.items()})


def t(text: str, /, context: str | None = None, **values) -> str:
    return _words(text, None, None, context, values)


def tn(one: str, other: str, n, /, context: str | None = None, **values) -> str:
    return _words(one, other, n, context, values)


class Text(str):
    """A text made once for two readers.

    As a string it is the English text, so the log, `wf doctor`, `wf report`,
    comparisons and everything else that treats it as a `str` are as before.
    The interface asks `shown()` for the words in its language. String
    operations (an f-string, `+`, `join`, `upper`) give a plain English
    string: compose with `msg` and `join` instead.
    """

    def __new__(cls, english: str, recipe: tuple):
        made = super().__new__(cls, english)
        made._recipe = recipe
        return made

    def __reduce__(self):
        return (Text, (str.__str__(self), self._recipe))


def _english(value):
    return str.__str__(value) if isinstance(value, Text) else value


def _text(one: str, other: str | None, n, context: str | None, values: dict) -> Text:
    english_values = {key: _english(value) for key, value in values.items()}
    if other is not None:
        english_values = {"n": n, **english_values}
    english = one if other is None or n == 1 else other
    return Text(_fill(english, english, english_values),
                ("words", one, other, n, context, values))


def msg(text: str, /, context: str | None = None, **values) -> Text:
    return _text(text, None, None, context, values)


def msgn(one: str, other: str, n, /, context: str | None = None, **values) -> Text:
    return _text(one, other, n, context, values)


def N_(text: str, context: str | None = None) -> Text:
    """Mark a constant: the English string stays what the code compares with,
    `shown()` translates it where it is displayed."""
    return Text(text, ("words", text, None, None, context, {}))


def fill(template: Text, **values) -> Text:
    """A constant marked with `N_`, its placeholders filled."""
    return _text(str.__str__(template), None, None, None, values)


def read_back(stored: str, templates) -> str:
    """The `Text` behind an English line that was stored as a plain string.

    `templates` are the `N_` constants the writer fills, the most specific
    first; what a placeholder holds is read back the same way. A line no
    template made comes back as it is, a date among them as `dated` has it.
    """
    for template in templates:
        pattern = "".join(
            re.escape(literal) + ("" if field is None else f"(?P<{field}>.+?)")
            for literal, field, _spec, _conversion
            in string.Formatter().parse(str.__str__(template)))
        match = re.fullmatch(pattern, stored or "", re.DOTALL)
        if match:
            return fill(template, **{name: read_back(value, templates)
                                     for name, value in match.groupdict().items()})
    return dated(stored)


def error_text(exc: BaseException):
    """What an exception says: its `Text` where it was raised with one, so that
    `shown()` can translate it, else the string."""
    if len(exc.args) == 1 and isinstance(exc.args[0], Text):
        return exc.args[0]
    return str(exc)


def figure(value, spec: str) -> Text:
    """A number formatted by `spec`, with the decimal and the thousands mark of
    the interface's language."""
    return Text(format(value, spec), ("number", value, spec))


def grouped(number: int) -> Text:
    """A whole number that stands alone, in a cell or a list: as it is in
    English, with the thousands mark where the language writes one. Numbers
    that fill a placeholder get theirs by themselves; years, identifiers and
    pixels never go through here."""
    return Text(str(number), ("grouped", number))


def before_capitals(text: str) -> str:
    """`text` for a place that sets it in capitals itself, as the theme does
    with headings: the letters that would come out wrong there are capitals
    already, the rest is as it was. Nothing changes in most languages."""
    text = str(text)
    for small, capital in _language().capitals:
        text = text.replace(small, capital)
    return text


def capitals(text: str) -> str:
    """`text` in capitals as the interface's language writes them: Turkish has
    a dotted capital for i and a plain one for the dotless i."""
    return before_capitals(text).upper()


def quoted(value: str) -> Text:
    """A word the user typed or read, set off in a sentence: as `repr` writes
    it in English, in the language's own quotation marks elsewhere."""
    return Text(repr(_english(value)), ("quoted", value))


#: A date as it is stored and as English writes it, with or without the time of
#: day and the zone name behind it.
_DATE = re.compile(r"(\d{4})-(\d\d)-(\d\d)(?: (\d\d:\d\d)(?::\d\d)?)?( UTC)?")


def dated(value, time: bool = False):
    """A date in the interface's order: as English writes it (2026-10-14
    12:00), in German 14.10.2026 12:00, else as `DESCRIPTIONS` has it.

    `value` is a `date` or `datetime`, whose time of day is written when `time`
    asks for it, or a stored text "YYYY-MM-DD" with or without "HH:MM[:SS]" and
    " UTC", which English shows as it is. Anything else comes back unchanged.
    """
    if isinstance(value, datetime.date):
        value = value.strftime("%Y-%m-%d %H:%M" if time else "%Y-%m-%d")
    if not isinstance(value, str) or isinstance(value, Text):
        return value
    match = _DATE.fullmatch(value)
    if match is None:
        return value
    return Text(value, ("date", *match.groups()))


def join(separator: str, parts) -> Text:
    """`separator.join(parts)` that keeps the parts translatable."""
    parts = tuple(parts)
    return Text(separator.join(_english(part) for part in parts),
                ("join", separator, parts))


def shown(value):
    """`value` in the interface's language; anything that is not a `Text`
    (a name of the game, data, a number) comes back unchanged."""
    if not isinstance(value, Text):
        return value
    kind = value._recipe[0]
    if kind == "join":
        _kind, separator, parts = value._recipe
        return separator.join(str(shown(part)) for part in parts)
    if kind == "number":
        _kind, number, spec = value._recipe
        language = _language()
        return format(number, spec).translate(str.maketrans(
            {",": language.thousands, ".": language.decimal}))
    if kind == "grouped":
        # `format`, not `str`: the mark is written by `__format__`.
        return format(_value("", value._recipe[1]), "")
    if kind == "date":
        order = _language().date
        if order is None:
            return str.__str__(value)
        _kind, year, month, day, clock, zone = value._recipe
        return (order.format(year=year, month=month, day=day)
                + (f" {clock}" if clock else "") + (zone or ""))
    if kind == "quoted":
        marks = _language().quotes
        if marks is None:
            return str.__str__(value)
        return f"{marks[0]}{shown(value._recipe[1])}{marks[1]}"
    return _words(*value._recipe[1:])
