"""Prime parts, built items and relics written to a file for other programs.

The file is JSON, described in `docs/DATA-SOURCES.md`. It is written only:
nothing reads it back. A backup (`wft.data.backup`) is what restores, and its
rows are what stands here, so the two cannot disagree on what is held.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone

from wft.data import backup, db
from wft.paths import write_whole
from wft.upgrades import holdings

FORMAT = "warframe-tracker-inventory"
VERSION = 1


def _utc(stored: str | None) -> str | None:
    """A time of the database as `2026-01-02T03:04:05Z`, None where there is
    none. Every writer of the holdings stores UTC, in 2 spellings."""
    if not stored:
        return None
    try:
        return holdings.stored_time(stored).replace(" ", "T") + "Z"
    except ValueError:
        return None


def _item_facts(connection: sqlite3.Connection) -> dict[str, dict]:
    """What the game data says of each item, by unique name."""
    return {row["unique_name"]: {"category": row["category"],
                                 "prime": bool(row["is_prime"])}
            for row in connection.execute(
                "SELECT unique_name, category, is_prime FROM items")}


def _part_facts(connection: sqlite3.Connection) -> dict[str, dict]:
    """What the game data says of each part, by unique name. A part that is
    another name for one (`alias_of`) takes that part's item if it has none."""
    return {row["unique_name"]: {"item": row["item"],
                                 "needed": row["count_needed"],
                                 "blueprint": bool(row["is_blueprint"])}
            for row in connection.execute(
                "SELECT p.unique_name, p.count_needed, p.is_blueprint, "
                "COALESCE(p.item_unique, t.item_unique) AS item "
                "FROM parts p LEFT JOIN parts t ON t.unique_name = p.alias_of")}


def _rows(found: list[dict], key: str, about=lambda unique: {},
          more=lambda row: {}) -> list[dict]:
    return sorted(
        ({"unique_name": row[key], "name": row["name"], **about(row[key]),
          "count": row["count"], **more(row), "source": row["source"],
          "updated_at": _utc(row["updated_at"])} for row in found),
        key=lambda row: row["unique_name"])


def write(connection: sqlite3.Connection, path) -> tuple[int, int, int]:
    """Write what is held to `path`, and say how many parts, built items and
    relics the file has."""
    held = backup.export_holdings(connection)
    part_facts = _part_facts(connection)
    item_facts = _item_facts(connection)
    # What a row says where the game data no longer has the thing.
    no_part = dict.fromkeys(("item", "needed", "blueprint"))
    no_item = dict.fromkeys(("category", "prime"))
    parts = _rows([row for row in held["parts"] if row["count"] > 0],
                  "part_unique",
                  lambda unique: part_facts.get(unique, no_part))
    # An item that is mastered and no longer held is a row of its own.
    items = _rows([row for row in held["items"]
                   if row["count"] > 0 or row["mastered"]],
                  "item_unique",
                  lambda unique: item_facts.get(unique, no_item),
                  lambda row: {"mastered": bool(row["mastered"])})
    relics = _rows([row for row in held["relics"] if row["count"] > 0],
                   "relic_unique")
    # The refinements of one relic share its printed name.
    for row in relics:
        if row["name"] is not None:
            row["name"] = db.relic_label(row["name"],
                                         db.refinement_of(row["unique_name"]))
    sections = []
    for title, rows in (("parts", parts), ("items", items), ("relics", relics)):
        lines = ",\n".join("  " + json.dumps(row, ensure_ascii=False)
                           for row in rows)
        sections.append(f' "{title}": [' + (f"\n{lines}\n " if rows else "") + "]")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    write_whole(path, (f'{{"format": "{FORMAT}", "version": {VERSION},\n'
                       f' "written_at": "{now}",\n'
                       + ",\n".join(sections) + "}\n"))
    return len(parts), len(items), len(relics)
