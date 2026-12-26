"""The language the game is set to: which one it is and what follows from it.

The language of the tracker's own interface is another question (`wft.i18n`).
The game may not be English: its reward screen
then shows other names, and the reading has to look for those. Everything that
differs by language is in `LANGUAGES`, so a word is written down once.

The language is the game's own answer: the log names it in its first lines.
Without a log, or when it names none, the system's language is taken if it is
listed here; a language in the log that is not listed means English.

No Qt and nothing outside the standard library: `wf doctor` asks the same
functions.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import unicodedata
from dataclasses import dataclass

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
    #: What a blueprint's name ends with on the reward screen.
    blueprint: str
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

    @property
    def generic_words(self) -> frozenset[str]:
        """What a tile of the inventory can read as without naming anything:
        the fillers, but the word for relic is part of a relic's name."""
        return self.fillers - {self.relic_word}


#: The names in capitals, for the line that says an update of them failed.
CAPITALS = {"en": N_("ENGLISH"), "de": N_("GERMAN")}

LANGUAGES = {
    "en": Language(
        code="en", label=N_("English"), tesseract="eng", package="tesseract-data-eng",
        blueprint="Blueprint",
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
        blueprint="Blaupause",                                  # game text
        reward_header="VOID-RISS/BELOHNUNGEN",                  # game text
        relic_shape="{era}-Relikt: {code} [{refinement}]",      # game text
        refinements=("Intakt", "Überragend", "Makellos", "Strahlend"),  # game text
        fillers=frozenset({"blaupause", "prime", "komponente", "teil", "set",
                           "relikt"}),                           # game text
        relic_word="relikt",                                    # game text
        whole_tab="ALLE",                                       # game text
        letters=(("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss"),  # game text
                 ("Ä", "A"), ("Ö", "O"), ("Ü", "U"), ("ẞ", "SS"))),  # game text
}

#: Codes the setting accepts, in the order it offers them.
SETTINGS = (AUTO, *LANGUAGES)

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
    letters = of(language).letters
    if not letters:
        return text
    text = clean(unicodedata.normalize("NFC", text))
    for old, new in letters:
        text = text.replace(old, new)
    return text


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
    if system in LANGUAGES and system != DEFAULT:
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
    if code not in LANGUAGES:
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
