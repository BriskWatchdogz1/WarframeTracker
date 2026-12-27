"""The language the game is set to: which one it is and what follows from it.

The language of the tracker's own interface is another question (`wft.i18n`).
The game may not be English: its reward screen
then shows other names, and the reading has to look for those. Everything that
differs by language is in `LANGUAGES`, so a word is written down once.

The language is the game's own answer: the log names it in its first lines.
Without a log, or when it names none, the system's language is taken if it is
released (`RELEASED`); a language in the log that is not released means English.
The setting may name any language listed here. Six of them were built from the
game's data and measured on pictures of public videos only (`untried`).

No Qt and nothing outside the standard library: `wf doctor` asks the same
functions.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import unicodedata
from dataclasses import dataclass
from functools import cached_property

from wft import i18n, portable
from wft.i18n import N_, join, msg

DEFAULT = "en"
AUTO = "auto"


@dataclass(frozen=True)
class Language:
    code: str
    #: The name in the interface.
    label: str
    #: The data of the OCR engine the reward screen is read with (`+` joins
    #: two), and the package of the language's own part.
    tesseract: str
    package: str
    #: What a blueprint is called on the reward screen, with `{item}` where
    #: the name of what it builds stands.
    blueprint_shape: str
    #: The yellow header of the reward screen.
    reward_header: str
    #: How the game writes a relic: era, code, refinement.
    relic_shape: str
    #: The refinements, lowest first.
    refinements: tuple[str, ...]
    #: Words that qualify a name without being one.
    fillers: frozenset[str]
    #: The one among them that says "relic".
    relic_word: str
    #: The title of the inventory tab that lists everything.
    whole_tab: str
    #: Letters that are compared as others, so that a reading without its dots
    #: still matches.
    letters: tuple[tuple[str, str], ...] = ()
    #: The sentences the log quotes from the dialog that asks before a relic is
    #: equipped, and before one is refined and equipped, with `{relic}` where the
    #: relic and its refinement stand (`wft.relic.eelog`). None while the
    #: sentence of a language is not known: it is in no text table of the game
    #: and only its own log can show it.
    equip_sentence: str | None = None
    refine_sentence: str | None = None
    #: Readings and names are compared on the base letters: the accents of
    #: this language are dropped on both sides, a reading loses them often.
    base_letters: bool = False
    #: The word that ties a part's name to its item's where the part stands in
    #: front; "" where there is none.
    part_joint: str = ""
    #: The eras the game writes differently from the database, as
    #: (database, game).
    eras: tuple[tuple[str, str], ...] = ()
    #: Built from the game's data alone, no game in this language was tried.
    untried: bool = False

    @property
    def blueprint(self) -> str:
        """The language's word for a blueprint, without the name's place."""
        return self.blueprint_shape.replace("{item}", " ").strip(" ()\u2014-:")

    @cached_property
    def compared_fillers(self) -> frozenset[str]:
        """The fillers as they stand in a normalised reading."""
        return frozenset(_folded(self, word).casefold() for word in self.fillers)

    @cached_property
    def generic_words(self) -> frozenset[str]:
        """What a tile of the inventory can read as without naming anything:
        the fillers, but the word for relic is part of a relic's name."""
        return self.compared_fillers - {_folded(self, self.relic_word).casefold()}


#: The names in capitals, for the line that says an update of them failed.
CAPITALS = {"en": N_("ENGLISH"), "de": N_("GERMAN"), "fr": N_("FRENCH"),
            "es": N_("SPANISH"), "it": N_("ITALIAN"), "pt": N_("PORTUGUESE"),
            "pl": N_("POLISH"), "tr": N_("TURKISH")}

LANGUAGES = {
    "en": Language(
        code="en", label=N_("English"), tesseract="eng", package="tesseract-data-eng",
        blueprint_shape="{item} Blueprint",
        reward_header="VOID FISSURE/REWARDS",
        relic_shape="{era} {code} Relic [{refinement}]",
        refinements=("Intact", "Exceptional", "Flawless", "Radiant"),
        fillers=frozenset({"blueprint", "prime", "component", "part", "set",
                           "relic"}),
        relic_word="relic",
        whole_tab="ALL",
        equip_sentence="Are you sure you want to equip {relic} for this mission?",
        refine_sentence=("Are you sure you want to refine and equip {relic}? "
                         "It will cost")),
    "de": Language(
        # Both models: on frames of a German game scaled to 1080p, German
        # alone named 43 of 78 cards, with the English model beside it 49. It
        # costs about twice the time of one model.
        code="de", label=N_("German"), tesseract="deu+eng", package="tesseract-data-deu",
        blueprint_shape="{item} Blaupause",                     # game text
        reward_header="VOID-RISS/BELOHNUNGEN",                  # game text
        relic_shape="{era}-Relikt: {code} [{refinement}]",      # game text
        refinements=("Intakt", "Überragend", "Makellos", "Strahlend"),  # game text
        fillers=frozenset({"blaupause", "prime", "komponente", "teil", "set",
                           "relikt"}),                           # game text
        relic_word="relikt",                                    # game text
        whole_tab="ALLE",                                       # game text
        letters=(("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss"),  # game text
                 ("Ä", "A"), ("Ö", "O"), ("Ü", "U"), ("ẞ", "SS"))),  # game text
    # The six below are built from the game's text tables. What those do not
    # hold was read off pictures of public videos where one showed it (the
    # header of the reward screen, the title of the tab that lists everything,
    # seen on the relic screen), and stays empty where none did: that title in
    # Italian and Portuguese, and the sentences of the dialogs in all six.
    "fr": Language(
        code="fr", label=N_("French"), tesseract="fra+eng", package="tesseract-data-fra",
        blueprint_shape="{item} (Schéma)",                      # game text
        reward_header="FISSURE DU NÉANT/RÉCOMPENSES",           # picture
        relic_shape="Relique {era} {code} [{refinement}]",      # game text
        refinements=("Intacte", "Exceptionnelle", "Impeccable", "Éclatante"),  # game text
        fillers=frozenset({"schéma", "prime", "relique"}),      # game text
        relic_word="relique",                                   # game text
        whole_tab="TOUT",                                       # picture
        letters=(("œ", "oe"), ("Œ", "OE"), ("æ", "ae"), ("Æ", "AE")),
        base_letters=True, untried=True),
    "es": Language(
        code="es", label=N_("Spanish"), tesseract="spa+eng", package="tesseract-data-spa",
        blueprint_shape="Plano de {item}",                      # game text
        reward_header="FISURA DEL VACÍO/RECOMPENSAS",           # picture
        relic_shape="Reliquia {era} {code} [{refinement}]",     # game text
        refinements=("Intacta", "Excepcional", "Perfecta", "Radiante"),  # game text
        fillers=frozenset({"plano", "de", "prime", "reliquia"}),  # game text
        relic_word="reliquia",                                  # game text
        whole_tab="TODOS",                                      # picture
        base_letters=True, untried=True,
        part_joint="de",                                        # game text
        eras=(("Requiem", "Réquiem"),)),                        # game text
    "it": Language(
        code="it", label=N_("Italian"), tesseract="ita+eng", package="tesseract-data-ita",
        blueprint_shape="{item} (Schema)",                      # game text
        reward_header="FRATTURA VOID/RICOMPENSE",               # picture
        relic_shape="Reliquia {era} {code} [{refinement}]",     # game text
        refinements=("Intatta", "Eccezionale", "Impeccabile", "Radiante"),  # game text
        fillers=frozenset({"schema", "prime", "reliquia"}),     # game text
        relic_word="reliquia",                                  # game text
        whole_tab="",
        base_letters=True, untried=True),
    "pt": Language(
        code="pt", label=N_("Portuguese"), tesseract="por+eng", package="tesseract-data-por",
        blueprint_shape="{item} (Diagrama)",                    # game text
        reward_header="FENDA DO VOID/PRÊMIOS",                  # picture
        relic_shape="Relíquia {era} {code} [{refinement}]",     # game text
        refinements=("Intacta", "Excepcional", "Impecável", "Radiante"),  # game text
        fillers=frozenset({"diagrama", "prime", "relíquia"}),   # game text
        relic_word="relíquia",                                  # game text
        whole_tab="",
        base_letters=True, untried=True,
        eras=(("Requiem", "Réquiem"),)),                        # game text
    "pl": Language(
        code="pl", label=N_("Polish"), tesseract="pol+eng", package="tesseract-data-pol",
        blueprint_shape="{item} \u2014 SCHEMAT",                # game text
        reward_header="SZCZELINA PUSTKI/NAGRODY",               # picture
        relic_shape="Relikt {era} {code} [{refinement}]",       # game text
        refinements=("Nietknięty", "Wyjątkowy", "Idealny", "Promienny"),  # game text
        fillers=frozenset({"schemat", "prime", "relikt"}),      # game text
        relic_word="relikt",                                    # game text
        whole_tab="WSZYSTKO",                                   # picture
        letters=(("ł", "l"), ("Ł", "L")),                       # game text
        base_letters=True, untried=True),
    "tr": Language(
        code="tr", label=N_("Turkish"), tesseract="tur+eng", package="tesseract-data-tur",
        blueprint_shape="{item} Kalıp",                         # game text
        reward_header="VOID ÇATLAĞI/ÖDÜLLER",                   # picture
        relic_shape="{era} {code} Relik [{refinement}]",        # game text
        refinements=("Sağlam", "Olağanüstü", "Kusursuz", "Göz Alıcı"),  # game text
        fillers=frozenset({"kalıp", "prime", "relik"}),         # game text
        relic_word="relik",                                     # game text
        whole_tab="TÜMÜ",                                       # picture
        letters=(("ı", "i"), ("İ", "I")),                       # game text
        base_letters=True, untried=True),
}

#: The languages a user can get: offered in Settings and taken from the game's
#: log or the system's language. One that is listed and not released would be
#: read only when the setting `game.language` names it; there is none now. The
#: six marked `untried` were measured on pictures of public videos, not in a
#: game of the tracker's own: Settings says so beside their names.
RELEASED = tuple(LANGUAGES)

#: What the setting's list in Settings offers, in this order.
SETTINGS = (AUTO, *RELEASED)

SOFT_HYPHEN = "\u00ad"

#: The two lines of the log that name the language, and how much of the file
#: they are looked for in: both come within the first hundred lines. Nothing but
#: the code is taken out of the file.
_USING = re.compile(r"Using language: _([A-Za-z]{2,3})\b")
_ARGUMENT = re.compile(r"Process Command-line:[^\r\n]* -language:([A-Za-z]{2,3})\b")
_HEAD_BYTES = 256 * 1024


def of(code: str) -> Language:
    return LANGUAGES.get(code) or LANGUAGES[DEFAULT]


def clean(name: str) -> str:
    """A name from the game's data without what never shows on the screen."""
    return name.replace(SOFT_HYPHEN, "")


def fold(text: str, language: str) -> str:
    """The text as readings and names are compared in this language; English is
    returned as it came."""
    return _folded(of(language), text)


def _folded(language: Language, text: str) -> str:
    if not (language.letters or language.base_letters):
        return text
    text = clean(unicodedata.normalize("NFC", text))
    for old, new in language.letters:
        text = text.replace(old, new)
    if language.base_letters:
        text = unicodedata.normalize("NFC", "".join(
            char for char in unicodedata.normalize("NFKD", text)
            if not unicodedata.combining(char)))
    return text


def blueprint_name(item: str, language: str) -> str:
    """What the screen calls the blueprint of `item`, a name in `language`."""
    return of(language).blueprint_shape.format(item=item)


def part_only(whole: str, item: str, language: str) -> str:
    """A part's name without its item's, both as the game writes them in
    `language`, which is not English. Where nothing of the item is found the
    whole name comes back; "" when nothing but the item is there."""
    entry = of(language)
    if not entry.base_letters:          # the item's name stands in front
        return whole.removeprefix(item).strip(" :")
    rest, found = whole, 0
    if item:
        rest, found = re.subn(rf"(?<!\w){re.escape(item)}(?!\w)", " ", whole,
                              count=1, flags=re.IGNORECASE)
    if not found:
        return whole
    rest = " ".join(rest.split()).strip(" :-\u2014\u2013")
    if rest.startswith("(") and rest.endswith(")") and rest.count("(") == 1:
        rest = rest[1:-1]
    if entry.part_joint:
        rest = re.sub(rf"\s+{re.escape(entry.part_joint)}(?=$|\s*\()", "", rest)
    return rest


def era_shown(era: str, language: str) -> str:
    """An era of the database as the game writes it."""
    return dict(of(language).eras).get(era, era)


def era_english(era: str) -> str:
    """An era the game writes, as the database has it."""
    for language in LANGUAGES.values():
        for english, shown in language.eras:
            if shown == era:
                return english
    return era


@dataclass(frozen=True)
class Detected:
    code: str
    #: Where the answer comes from, for the log and `wf doctor`.
    source: str

    def describe(self) -> str:
        return join("", [of(self.code).label, " (", self.source, ")"])


def from_log(text: str) -> str | None:
    """The language code a piece of the log names, or None. The line that says
    what the game uses counts before the command line."""
    found = _USING.search(text) or _ARGUMENT.search(text)
    return found.group(1).lower() if found else None


def _without_log(why: str) -> Detected:
    """The answer when the log gives none: the system's language if the tracker
    reads it, else English."""
    system = i18n.system_language()
    if system in RELEASED and system != DEFAULT:
        return Detected(system, msg("the system's language, {why}", why=why))
    return Detected(DEFAULT, msg("default, {why}", why=why))


def current(cfg) -> Detected:
    """The game's language: the setting `game.language`, else what the log says,
    else the system's."""
    chosen = str(cfg.get("game.language", AUTO) or AUTO).strip().lower()
    if chosen in LANGUAGES:
        return Detected(chosen, msg("set in Settings"))
    try:
        with open(cfg.path("paths.ee_log"), "rb") as handle:
            head = handle.read(_HEAD_BYTES).decode("utf-8", errors="replace")
    except OSError:
        return _without_log(msg("the game log cannot be read"))
    code = from_log(head)
    if code is None:
        return _without_log(msg("the game log names no language"))
    if code not in RELEASED:
        return Detected(DEFAULT, msg("default, the game log names {code}, "
                                     "which the tracker does not know",
                                     code=repr(code)))
    return Detected(code, msg("from the game log"))


def ocr_problem(language: str) -> str | None:
    """Why this language cannot be read here, or None. Asked of `tesseract`
    itself; None too when there is no `tesseract` to ask, which is reported
    where that is checked."""
    wanted = of(language)
    tool = shutil.which("tesseract")
    if not tool:
        return None
    try:
        done = subprocess.run([tool, "--list-langs"], capture_output=True,
                              text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    installed = done.stdout.split()
    if done.returncode != 0 or all(part in installed
                                   for part in wanted.tesseract.split("+")):
        return None
    return msg("Tesseract's {language} data is missing ({hint})",
               language=wanted.label,
               hint=portable.package_hint(wanted.package))
