"""The words the Import and Inventory pages show for keys of the database.

A kind, a category and a source are keys: the code compares them and the
database stores them. In English the pages show the key itself; `shown()`
gives the interface's word for it.
"""
from __future__ import annotations

from wft.i18n import N_

#: The kinds of a row an import writes.
KINDS = {
    "part": N_("part", "kind"), "item": N_("item", "kind"),
    "relic": N_("relic", "kind"), "mastery": N_("mastery", "kind"),
}

#: The inventory categories.
CATEGORIES = {
    "warframe": N_("warframe", "category"), "primary": N_("primary", "category"),
    "secondary": N_("secondary", "category"), "melee": N_("melee", "category"),
    "archwing": N_("archwing", "category"), "archgun": N_("archgun", "category"),
    "archmelee": N_("archmelee", "category"),
    "necramech": N_("necramech", "category"),
    "companion": N_("companion", "category"),
    "companion_weapon": N_("companion_weapon", "category"),
    "beast": N_("beast", "category"), "amp": N_("amp", "category"),
    "weapon": N_("weapon", "category"), "special": N_("special", "category"),
    "other": N_("other", "category"),
    "component_only": N_("component_only", "category"),
    "reward_other": N_("reward_other", "category"),
    "unknown": N_("unknown", "category"),
}


def kind_word(kind: str) -> str:
    return KINDS.get(kind, kind)


def category_word(category: str | None) -> str:
    return CATEGORIES.get(category, category or "")
