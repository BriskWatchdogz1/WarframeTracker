"""Why a list is empty, where the reason is that nothing is there yet.

A page asks this before it blames its filters: without game data nothing can
be named, and without an inventory there is nothing to list. Both sentences
name the next step.
"""
from __future__ import annotations

from wft.data import db as dbq
from wft.i18n import N_, shown

NO_DATA = N_("Nothing to show yet: the game data is not downloaded. Open "
             "Setup (bottom left) and press Download game data.")
NO_INVENTORY = N_("Nothing to show yet: no inventory is recorded. Record it "
                  "on the Import page, or add items by hand under Collection "
                  "→ Add and correct.")


def no_game_data(connection) -> bool:
    return connection.execute("SELECT 1 FROM items LIMIT 1").fetchone() is None


def nothing_yet(connection) -> str:
    """The sentence in the interface's language, or "" where there is game
    data and something is recorded."""
    if no_game_data(connection):
        return str(shown(NO_DATA))
    counts = dbq.holdings_counts(connection)
    if not any(counts[kind][0]
               for kind in ("parts", "items", "relics", "upgrades")):
        return str(shown(NO_INVENTORY))
    return ""
