"""Writing the inventory out, and reading it back.

The holdings are the only thing here that cannot be regenerated: the
manifests reload in three seconds, but a recording takes minutes to make and
minutes to read, and a hand-entered correction is gone for good, so they need a
way to be saved.

The file carries names beside identifiers. The identifiers are what restore
uses — they are stable and unambiguous — but a backup nobody can read is a
backup nobody checks, and a name is what tells you whether the file you are
about to restore is the right one.

Mastery travels with it. It is a latch that no scan clears, so losing it means
losing the record of everything sold, which is the part that cannot be
re-scanned at all.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone

from wft.i18n import msg
from wft.upgrades import holdings as upgrade_holdings

#: Bumped when the shape changes in a way an older reader would misread.
FORMAT = 1
#: A backup of a full inventory is well under 1 MB.
MAX_BYTES = 16 << 20


def export_holdings(connection: sqlite3.Connection) -> dict:
    """Everything the user put in, in a form that can be read back."""
    parts = [dict(row) for row in connection.execute(
        "SELECT o.part_unique, p.name, o.count, o.source, o.updated_at "
        "FROM owned_parts o LEFT JOIN parts p ON p.unique_name = o.part_unique "
        "ORDER BY p.name")]
    items = [dict(row) for row in connection.execute(
        "SELECT o.item_unique, i.name, o.count, o.mastered, o.source, o.updated_at "
        "FROM owned_items o LEFT JOIN items i ON i.unique_name = o.item_unique "
        "ORDER BY i.name")]
    relics = [dict(row) for row in connection.execute(
        "SELECT o.relic_unique, r.name, o.count, o.source, o.updated_at "
        "FROM owned_relics o LEFT JOIN relics r ON r.unique_name = o.relic_unique "
        "ORDER BY r.name")]
    # Mods and arcanes, one row per thing and rank.
    upgrades = [dict(row) for row in connection.execute(
        "SELECT o.unique_name, u.name, o.rank, o.count, o.source, o.updated_at "
        "FROM owned_upgrades o LEFT JOIN upgrades u "
        "ON u.unique_name = o.unique_name ORDER BY u.name, o.unique_name, o.rank")]
    # The dismissed readings are user decisions too, and re-answering forty of
    # them is the same tedium as the review they came from.
    ignores = [row["reading"] for row in connection.execute(
        "SELECT reading FROM learned_ignores ORDER BY reading")]

    # The copies a player keeps for themselves: a decision of theirs, like
    # the above.
    kept = [row["item_unique"] for row in connection.execute(
        "SELECT item_unique FROM kept_items ORDER BY item_unique")]

    return {
        "format": FORMAT,
        "written_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "counts": {"parts": len(parts), "items": len(items),
                   "relics": len(relics), "dismissed": len(ignores),
                   "kept": len(kept), "upgrades": len(upgrades)},
        "parts": parts,
        "items": items,
        "relics": relics,
        "dismissed": ignores,
        "kept": kept,
        "upgrades": upgrades,
    }


def write(connection: sqlite3.Connection, path: str) -> dict:
    data = export_holdings(connection)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=1, ensure_ascii=False)
    return data["counts"]


def _rows(data: dict, key: str) -> list:
    rows = data.get(key, [])
    if not isinstance(rows, list):
        raise ValueError(msg("That backup is damaged: '{key}' is not a list.",
                             key=key))
    return rows


def _number(value) -> bool:
    return value is None or (isinstance(value, int) and abs(value) < 2 ** 62)


def validate(data) -> None:
    """Every row of a backup, before any of it is written."""
    if not isinstance(data, dict) or "parts" not in data or "items" not in data:
        raise ValueError(msg("That JSON is not an inventory backup."))
    version = data.get("format", 0)
    if not isinstance(version, int):
        raise ValueError(msg("That backup is damaged: its format is not a number."))
    if version > FORMAT:
        raise ValueError(msg(
            "That backup is format {version} and this build reads {format}. "
            "Update the tool rather than restoring it half-read.",
            version=version, format=FORMAT))
    for key, identifier in (("parts", "part_unique"), ("items", "item_unique"),
                            ("relics", "relic_unique")):
        for position, row in enumerate(_rows(data, key), start=1):
            if not (isinstance(row, dict)
                    and isinstance(row.get(identifier), str) and row[identifier]
                    and _number(row.get("count"))
                    and _number(row.get("mastered"))
                    and all(row.get(text) is None or isinstance(row[text], str)
                            for text in ("source", "updated_at"))):
                raise ValueError(msg(
                    "That backup is damaged: entry {position} of '{key}' is "
                    "incomplete or has a value of the wrong kind.",
                    position=position, key=key))
    for position, row in enumerate(_rows(data, "upgrades"), start=1):
        if not (isinstance(row, dict)
                and isinstance(row.get("unique_name"), str) and row["unique_name"]
                and isinstance(row.get("rank"), int) and _number(row["rank"])
                and row["rank"] >= upgrade_holdings.UNKNOWN_RANK
                and isinstance(row.get("count"), int) and _number(row["count"])
                and row["count"] >= 0
                and all(row.get(text) is None or isinstance(row[text], str)
                        for text in ("source", "updated_at"))):
            raise ValueError(msg(
                "That backup is damaged: entry {position} of '{key}' is "
                "incomplete or has a value of the wrong kind.",
                position=position, key="upgrades"))
    for key in ("dismissed", "kept"):
        if not all(isinstance(entry, str) and entry for entry in _rows(data, key)):
            raise ValueError(msg("That backup is damaged: '{key}' holds "
                                 "something that is not a name.", key=key))


def counts(data: dict) -> dict:
    """What a validated backup holds, counted from its rows."""
    return {key: len(data.get(key, []))
            for key in ("parts", "items", "relics", "dismissed", "kept",
                        "upgrades")}


def holdings(data: dict) -> dict:
    """The pieces and kinds in a validated backup, counted as the database's are.

    Without "upgrades" for a backup from before mods and arcanes were kept.
    """
    from wft.data.db import holdings_of

    def rows(key):
        return [{"count": row.get("count") or 0, "mastered": row.get("mastered")}
                for row in data.get(key, [])]

    return holdings_of(rows("parts"), rows("items"), rows("relics"),
                       data.get("upgrades"))


def read(path: str) -> dict:
    """Load a backup, or raise with something a person can act on."""
    try:
        # Read to the limit rather than asking for the size first: not every
        # path has one that means anything.
        with open(path, "rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
        if len(raw) <= MAX_BYTES:
            data = json.loads(raw.decode("utf-8"))
    except OSError as exc:
        raise ValueError(msg("Could not read that file: {error}",
                             error=str(exc))) from exc
    except (ValueError, RecursionError) as exc:  # not JSON, not UTF-8
        raise ValueError(msg("That file is not a backup written by this "
                             "tool.")) from exc

    if len(raw) > MAX_BYTES:
        raise ValueError(msg("That file is larger than {size} MB, which no "
                             "backup of this tool is.", size=MAX_BYTES >> 20))
    validate(data)
    return data


def restore(connection: sqlite3.Connection, data: dict, replace: bool = True) -> dict:
    """Write a backup back into the database.

    `replace` empties the holdings first, which is what restoring a backup
    normally means. Without it the file is merged in, and merging counts would
    be a guess — so a row already present keeps the higher count, and mastery
    is or-ed, since a latch that either side set is set. The marks of kept
    copies follow the same split: replaced with the file when
    `replace`, added to otherwise. A backup from before them has no `kept`
    key; restoring it with `replace` clears the marks like every other table.
    Mods and arcanes are the exception: a backup without the `upgrades` key is
    from a build that did not know them, and leaves them as they are.

    All or nothing: the whole file is checked first and written as one
    transaction. ValueError when nothing was changed.
    """
    validate(data)
    try:
        with connection:  # commits, or rolls back on any error
            return _write(connection, data, replace)
    except sqlite3.Error as exc:
        raise ValueError(msg("The database did not take the backup: {error}",
                             error=str(exc))) from exc


def _write(connection: sqlite3.Connection, data: dict, replace: bool) -> dict:
    written = {"parts": 0, "items": 0, "relics": 0, "dismissed": 0, "kept": 0,
               "upgrades": 0}
    if replace:
        for table in ("owned_parts", "owned_items", "owned_relics",
                      "learned_ignores", "kept_items"):
            connection.execute(f"DELETE FROM {table}")

    from wft.data.db import is_uncounted

    # An older backup can carry a count of Forma; it stays out.
    for row in data.get("parts", []):
        if is_uncounted(connection, row["part_unique"]):
            continue
        connection.execute(
            "INSERT INTO owned_parts(part_unique, count, source, updated_at) "
            "VALUES(?,?,?,?) ON CONFLICT(part_unique) DO UPDATE SET "
            "count = MAX(count, excluded.count), source = excluded.source",
            (row["part_unique"], int(row.get("count") or 0),
             row.get("source") or "restored", row.get("updated_at")))
        written["parts"] += 1

    for row in data.get("items", []):
        if is_uncounted(connection, row["item_unique"]):
            continue
        connection.execute(
            "INSERT INTO owned_items(item_unique, count, mastered, source, updated_at) "
            "VALUES(?,?,?,?,?) ON CONFLICT(item_unique) DO UPDATE SET "
            "count = MAX(count, excluded.count), "
            "mastered = MAX(mastered, excluded.mastered), "
            "source = excluded.source",
            (row["item_unique"], int(row.get("count") or 0),
             int(row.get("mastered") or 0), row.get("source") or "restored",
             row.get("updated_at")))
        written["items"] += 1

    for row in data.get("relics", []):
        connection.execute(
            "INSERT INTO owned_relics(relic_unique, count, source, updated_at) "
            "VALUES(?,?,?,?) ON CONFLICT(relic_unique) DO UPDATE SET "
            "count = MAX(count, excluded.count), source = excluded.source",
            (row["relic_unique"], int(row.get("count") or 0),
             row.get("source") or "restored", row.get("updated_at")))
        written["relics"] += 1

    if "upgrades" in data:
        written["upgrades"] = upgrade_holdings.put_back(
            connection, data["upgrades"], replace)

    for reading in data.get("dismissed", []):
        connection.execute(
            "INSERT OR IGNORE INTO learned_ignores(reading) VALUES(?)", (reading,))
        written["dismissed"] += 1

    for unique in data.get("kept", []):
        connection.execute(
            "INSERT OR IGNORE INTO kept_items(item_unique, updated_at) "
            "VALUES(?, datetime('now'))", (unique,))
        written["kept"] += 1

    return written
