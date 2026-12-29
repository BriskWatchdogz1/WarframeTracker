"""The mods and arcanes held, each rank of one thing with its own count.

Kept in `owned_upgrades`, and written here only. `set_count`, `write_reading`
and `move` go through `_put`; a backup is put back with `put_back`, and a whole
source goes with `remove_source`.
"""
from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from typing import NamedTuple

from wft.upgrades import catalogue

#: The rank of a copy whose rank could not be told.
UNKNOWN_RANK = -1
#: The largest number the field of the correction window takes. Far above what
#: anybody holds: a smaller limit would show a count from a file too low, and
#: saving would write that.
MOST_IN_FIELD = 999_999


class Totals(NamedTuple):
    owned: int            # different collectable things held
    copies: int           # copies of every thing held, specials included
    collectable: int      # collectable things the game has
    read_at: str | None   # of the newest reading still standing, UTC


def _refusal(connection: sqlite3.Connection, unique_name: str,
             rank: int) -> str | None:
    """Why no copy can be held under this thing and rank, or None."""
    row = catalogue.get(connection, unique_name)
    if row is None:
        return f"unknown mod or arcane: {unique_name}"
    if not UNKNOWN_RANK <= rank <= row["max_rank"]:
        return f"{row['name']} has no rank {rank} (0 to {row['max_rank']})"
    return None


def _check(connection: sqlite3.Connection, unique_name: str, rank: int,
           count: int) -> None:
    """Raise ValueError where `count` may not be written.

    A stored row can always be removed, also one the game no longer knows.
    """
    if count < 0:
        raise ValueError(f"a count below 0: {count}")
    if count == 0 and rank in held(connection, unique_name):
        return
    refusal = _refusal(connection, unique_name, rank)
    if refusal:
        raise ValueError(refusal)


def _put(connection: sqlite3.Connection, unique_name: str, rank: int,
         count: int, source: str) -> None:
    _check(connection, unique_name, rank, count)
    if count == 0:
        connection.execute(
            "DELETE FROM owned_upgrades WHERE unique_name = ? AND rank = ?",
            (unique_name, rank))
        return
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    connection.execute(
        "INSERT INTO owned_upgrades(unique_name, rank, count, source, updated_at) "
        "VALUES(?,?,?,?,?) ON CONFLICT(unique_name, rank) DO UPDATE SET "
        "count = excluded.count, source = excluded.source, "
        "updated_at = excluded.updated_at",
        (unique_name, rank, count, source, now))


def _meant(connection: sqlite3.Connection, unique_name: str,
           rank: int) -> str:
    """The id to write for one that comes from outside. A row stored under the
    id itself is the one meant."""
    if rank in held(connection, unique_name):
        return unique_name
    return catalogue.resolve(connection, unique_name)


def set_count(connection: sqlite3.Connection, unique_name: str, rank: int,
              count: int, source: str = "manual") -> None:
    """Record how many copies of one rank are held; 0 removes the row."""
    unique_name = _meant(connection, unique_name, rank)
    _put(connection, unique_name, rank, count, source)
    connection.commit()


def set_only(connection: sqlite3.Connection, unique_name: str, rank: int,
             count: int, source: str = "manual") -> None:
    """Make `count` copies at `rank` all that is held of one thing, for a
    thing whose ranks mean nothing (charges)."""
    unique_name = _meant(connection, unique_name, rank)
    _check(connection, unique_name, rank, count)
    for other in held(connection, unique_name):
        if other != rank:
            _put(connection, unique_name, other, 0, source)
    _put(connection, unique_name, rank, count, source)
    connection.commit()


def move(connection: sqlite3.Connection, old: str, new: str) -> None:
    """Carry what is held and journalled under `old` over to `new`.

    Both have to be in the catalogue. Counts that meet under one rank are
    added, and a rank `new` does not have becomes unknown, so that no copy is
    lost. The caller commits.
    """
    highest = catalogue.get(connection, new)["max_rank"]

    def fitted(rank):
        return rank if rank <= highest else UNKNOWN_RANK

    for row in connection.execute(
            "SELECT rank, count, source FROM owned_upgrades "
            "WHERE unique_name = ?", (old,)).fetchall():
        rank = fitted(row["rank"])
        _put(connection, new, rank,
             held(connection, new).get(rank, 0) + row["count"], row["source"])
        _put(connection, old, row["rank"], 0, row["source"])

    for row in connection.execute(
            "SELECT import_id, rank, before, after, before_source "
            "FROM upgrade_observations WHERE unique_name = ?", (old,)).fetchall():
        connection.execute(
            "INSERT INTO upgrade_observations"
            "(import_id, unique_name, rank, before, after, before_source) "
            "VALUES(?,?,?,?,?,?) ON CONFLICT(import_id, unique_name, rank) "
            "DO UPDATE SET before = before + excluded.before, "
            "after = after + excluded.after",
            (row["import_id"], new, fitted(row["rank"]), row["before"] or 0,
             row["after"] or 0, row["before_source"]))
    connection.execute(
        "DELETE FROM upgrade_observations WHERE unique_name = ?", (old,))


def remove_source(connection: sqlite3.Connection, source: str) -> None:
    """Drop every row one source wrote. The caller commits."""
    connection.execute("DELETE FROM owned_upgrades WHERE source = ?", (source,))


def put_back(connection: sqlite3.Connection, rows: list[dict],
             replace: bool) -> int:
    """Write the rows of a backup and return how many; the caller commits.

    `replace` empties the holdings first; without it the higher count stays.
    Nothing is held against the catalogue: a backup says what was held, also
    before the game data is downloaded or after the game dropped a thing.
    """
    if replace:
        connection.execute("DELETE FROM owned_upgrades")
    found: dict[tuple[str, int], dict] = {}
    for row in rows:
        if not row.get("count"):
            continue
        key = (catalogue.resolve(connection, row["unique_name"]), row["rank"])
        if key in found:            # an alias and its thing: both were held
            row = {**row, "count": row["count"] + found[key]["count"]}
        found[key] = row
    written = 0
    for (unique_name, rank), row in found.items():
        connection.execute(
            "INSERT INTO owned_upgrades"
            "(unique_name, rank, count, source, updated_at) VALUES(?,?,?,?,?) "
            "ON CONFLICT(unique_name, rank) DO UPDATE SET "
            "count = MAX(count, excluded.count), source = excluded.source",
            (unique_name, rank, row["count"],
             row.get("source") or "restored", row.get("updated_at")))
        written += 1
    return written


def held(connection: sqlite3.Connection, unique_name: str) -> dict[int, int]:
    """rank -> count of one thing; empty when none is held."""
    return {row["rank"]: row["count"] for row in connection.execute(
        "SELECT rank, count FROM owned_upgrades WHERE unique_name = ? "
        "ORDER BY rank", (unique_name,))}


def source_of(connection: sqlite3.Connection, unique_name: str,
              rank: int) -> str | None:
    """Who wrote the row of one rank, or None where nothing is held."""
    row = connection.execute(
        "SELECT source FROM owned_upgrades WHERE unique_name = ? AND rank = ?",
        (unique_name, rank)).fetchone()
    return row["source"] if row else None


def all_held(connection: sqlite3.Connection,
             kind: str) -> dict[str, dict[int, int]]:
    """unique_name -> `held` for everything of a kind that is held."""
    found: dict[str, dict[int, int]] = {}
    for row in connection.execute(
            "SELECT o.unique_name, o.rank, o.count FROM owned_upgrades o "
            "JOIN upgrades u ON u.unique_name = o.unique_name "
            "WHERE u.kind = ? ORDER BY o.unique_name, o.rank", (kind,)):
        found.setdefault(row["unique_name"], {})[row["rank"]] = row["count"]
    return found


def totals(connection: sqlite3.Connection, kind: str) -> Totals:
    """The numbers for the head of a page of one kind."""
    everything = all_held(connection, kind)
    # A shadow is none to collect until something of it is held.
    collectable = ({row["unique_name"] for row in catalogue.all_of(
        connection, kind, collectable_only=True)}
        - (catalogue.shadows(connection) - everything.keys()))
    read_at = connection.execute(
        "SELECT MAX(COALESCE(i.read_at, i.written_at)) FROM imports i "
        "JOIN upgrade_observations o ON o.import_id = i.id "
        "JOIN upgrades u ON u.unique_name = o.unique_name "
        "WHERE u.kind = ? AND i.undone_at IS NULL", (kind,)).fetchone()[0]
    return Totals(
        owned=len(collectable & everything.keys()),
        copies=sum(sum(ranks.values()) for ranks in everything.values()),
        collectable=len(collectable),
        read_at=read_at)


def give_away(connection: sqlite3.Connection, unique_name: str, rank: int,
              count: int = 1) -> int:
    """Take copies off the count and return what is left.

    Raises ValueError, and writes nothing, when fewer are held than that.
    """
    have = held(connection, unique_name).get(rank, 0)
    if count < 1 or count > have:
        raise ValueError(f"cannot give away {count} of {have} held")
    set_count(connection, unique_name, rank, have - count)
    return have - count


def record(connection: sqlite3.Connection, import_id: int, unique_name: str,
           rank: int, before: int, after: int, before_source: str | None) -> None:
    """Note one row an import wrote, and what it replaced.

    A second write of the same row within one import keeps the first `before`.
    The caller commits.
    """
    connection.execute(
        "INSERT INTO upgrade_observations"
        "(import_id, unique_name, rank, before, after, before_source) "
        "VALUES(?,?,?,?,?,?) ON CONFLICT(import_id, unique_name, rank) "
        "DO UPDATE SET after = excluded.after",
        (import_id, unique_name, rank, before, after, before_source))


def stored_time(read_at: str) -> str:
    """A UTC time as the database keeps it. ValueError for anything else.

    Takes ISO 8601 (`2026-01-02T03:04:05Z`, or with an offset) and the form of
    SQLite (`2026-01-02 03:04:05`); a time without a zone is UTC.
    """
    try:
        if read_at[10] not in "T ":
            raise ValueError
        moment = datetime.fromisoformat(read_at)
        if moment.tzinfo is not None:
            moment = moment.astimezone(timezone.utc)
    except (ValueError, TypeError, IndexError, OverflowError):
        raise ValueError(f"not a time: {read_at!r}") from None
    return moment.strftime("%Y-%m-%d %H:%M:%S")


def wanted_rows(connection: sqlite3.Connection, kind: str,
                rows: dict[tuple[str, int], int],
                complete: bool) -> dict[tuple[str, int], int]:
    """The counts `write_reading` sets: those named, and for a complete
    reading 0 for everything else held of the kind."""
    wanted = dict(rows)
    if complete:
        for unique_name, ranks in all_held(connection, kind).items():
            for rank in ranks:
                wanted.setdefault((unique_name, rank), 0)
    return wanted


def write_reading(connection: sqlite3.Connection, kind: str,
                  rows: dict[tuple[str, int], int], *, complete: bool,
                  source: str, note: str = "",
                  read_at: str | None = None) -> int:
    """Write what one reading saw as an import, and return the import's id.

    `rows` maps (unique_name, rank) to the count. A complete reading shows all
    there is of its kind, so every other row of that kind goes to 0; an
    incomplete one sets nothing to 0 that it does not name. `read_at` is when
    the reading was taken (UTC), where that is not now. Nothing is written when
    a row or the time is refused (ValueError).
    """
    from wft.data import db          # it imports this module

    if kind not in catalogue.KINDS:
        raise ValueError(f"kind is one of {catalogue.KINDS}, not {kind!r}")
    seen: dict[tuple[str, int], int] = {}
    for (unique_name, rank), count in rows.items():
        key = (catalogue.resolve(connection, unique_name), rank)
        seen[key] = seen.get(key, 0) + count
    rows = seen
    for (unique_name, rank), count in rows.items():
        _check(connection, unique_name, rank, count)
        row = catalogue.get(connection, unique_name)
        if row is not None and row["kind"] != kind:
            raise ValueError(f"{row['name']} is not of the kind {kind!r}")

    if read_at is not None:
        read_at = stored_time(read_at)

    wanted = wanted_rows(connection, kind, rows, complete)

    import_id = db.start_import(connection, source, kind="upgrades", note=note,
                                read_at=read_at)
    try:
        for (unique_name, rank), count in wanted.items():
            old = connection.execute(
                "SELECT count, source FROM owned_upgrades "
                "WHERE unique_name = ? AND rank = ?",
                (unique_name, rank)).fetchone()
            before = old["count"] if old else 0
            if before or count:
                _put(connection, unique_name, rank, count, source)
            record(connection, import_id, unique_name, rank, before, count,
                   old["source"] if old else None)
        connection.commit()
    except Exception:
        connection.rollback()
        connection.execute("DELETE FROM imports WHERE id = ?", (import_id,))
        connection.commit()
        raise
    return import_id


def undo_steps(connection: sqlite3.Connection, import_id: int,
               left: dict) -> list[tuple]:
    """What taking an import back writes here, as (unique_name, rank, before,
    source). Adds to `left` what it leaves alone. Writes nothing.

    The rule is the one for parts: a row goes back only while it still stands
    as the import wrote it. A row that could not be written again, because the
    game data no longer has the thing or the rank, counts as changed.
    """
    steps: list[tuple] = []
    for row in connection.execute(
            "SELECT unique_name, rank, before, after, before_source "
            "FROM upgrade_observations WHERE import_id = ?",
            (import_id,)).fetchall():
        unique_name, rank = row["unique_name"], row["rank"]
        before, after = row["before"] or 0, row["after"] or 0
        if before == after:
            continue
        current = held(connection, unique_name).get(rank, 0)
        if current != after:
            left["already" if current == before else "changed"] += 1
        elif before and _refusal(connection, unique_name, rank):
            left["changed"] += 1
        else:
            steps.append((unique_name, rank, before,
                          row["before_source"] or "manual"))
    return steps
