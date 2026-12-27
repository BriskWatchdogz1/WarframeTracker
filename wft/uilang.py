"""The language of the tracker's own interface in words: which one the
setting and the system give, and why. `wf doctor`, the log, the diagnostic
report and the card in Settings ask the same function.

The rule itself is `wft.i18n.choice`; this is apart from it because the
catalogue's own module holds no texts of the catalogue. No Qt.
"""
from __future__ import annotations

from wft import i18n
from wft.i18n import join, msg, t

#: The settings `interface.language` takes, in the order Settings offers them:
#: the released languages.
SETTINGS = (i18n.AUTO, *i18n.RELEASED)


def chosen(cfg) -> str:
    """The setting as "auto" or a language's code, which may be one that is not
    released and so not among `SETTINGS`; anything else reads as "auto"."""
    value = str(cfg.get("interface.language", i18n.AUTO) or i18n.AUTO).strip().lower()
    return value if value in i18n.LANGUAGES else i18n.AUTO


def listed(code: str) -> str:
    """A language as the list in Settings shows it: named in itself, with a word
    about a translation nobody has proofread."""
    language = i18n.DESCRIPTIONS[code]
    if language.untried:
        return t("{language} (translated by machine, not proofread)",
                 language=language.name)
    return language.name


def describe(language: str, source: str) -> str:
    """"Deutsch (chosen in Settings)" for an answer of `i18n.choice`."""
    why = {
        "variable": msg("set by the variable {name}, which wins over the setting",
                        name=i18n.ENVIRONMENT),
        "setting": msg("chosen in Settings"),
        "system": msg("the system's language"),
        "default": msg("default, the system's language is none the tracker has"),
    }[source]
    return join("", [i18n.NAMES[language], " (", why, ")"])


def current(cfg) -> str:
    """What the next start of the tracker shows, and why."""
    return describe(*i18n.choice(chosen(cfg)))
