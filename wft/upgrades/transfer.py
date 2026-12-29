"""Holdings and prices of mods and arcanes read from a file, and written.

The file is JSON, described in `docs/DATA-SOURCES.md`. It serves 3 things: a
player brings in what another program has read (`wf upgrades import`), a
release is given the prices of the machine that builds it
(`wf upgrades write-prices`), and a start takes those in (`load_shipped`).
Another program gets the holdings with `wf upgrades write-holdings`.

`load` reads a file and checks its shape. `preview` holds it against a database
and writes nothing. `apply_holdings` and `apply_prices` write to the database;
what they would write is decided by the same functions `preview` counts with.

Times in the file are UTC as `2026-01-02T03:04:05Z`; in the database they are
as SQLite writes them.
"""
from __future__ import annotations

import datetime
import json
import re
import sqlite3
from pathlib import Path
from typing import NamedTuple

from wft import logfile
from wft.market import upgrades as market
from wft.paths import write_whole
from wft.upgrades import catalogue, holdings

FORMAT = "warframe-tracker-upgrades"
VERSION = 1
#: The prices a release brings, replaced before it is built.
SHIPPED_FILE = (Path(__file__).resolve().parent.parent / "data"
                / "upgrade_prices.json")
SHIPPED_KEY = "upgrade_prices_shipped"
#: `source` of the holdings an import from a file writes.
SOURCE = "upgrade-file"
#: A slug becomes part of an address, so nothing that ends or changes a path.
_SLUG = re.compile(r"(?!\.+$)[^/\\?#%\s]+")


class TransferError(ValueError):
    """The file cannot be read as one of these."""


class Transfer(NamedTuple):
    holdings: dict          # kind -> {"complete", "read_at", "rows": {(unique_name, rank): count}}
    prices: list            # of dicts with the fields of the file
    written_at: str | None  # of the prices, as the file has it
    problems: list[str]     # rows that were left out, one sentence each


# -- reading -----------------------------------------------------------------
def _whole(value) -> bool:
    return type(value) is int and value >= 0


def _time(value) -> str | None:
    """A time of the file in the database's form, or None where it is none."""
    if not isinstance(value, str):
        return None
    try:
        return holdings.stored_time(value)
    except ValueError:
        return None


def _rows_of(section, where: str) -> list:
    if not isinstance(section, dict) or not isinstance(section.get("rows"), list):
        raise TransferError(f"{where} has no list of rows.")
    return section["rows"]


def _holding(entry) -> tuple[tuple[str, int], int] | str:
    """((unique_name, rank), count) of one row, or what is wrong with it."""
    if not isinstance(entry, dict):
        return "is not an object"
    unique, count = entry.get("unique_name"), entry.get("count")
    if not isinstance(unique, str) or not unique:
        return "has no unique_name"
    if "rank" not in entry:
        return f"of {unique} has no rank (null where it is not known)"
    rank = entry["rank"]
    if rank is None:
        rank = holdings.UNKNOWN_RANK
    elif not _whole(rank):
        return f"of {unique} has the rank {rank!r}"
    if not _whole(count):
        return f"of {unique} has the count {count!r}"
    return (unique, rank), count


def _price(entry) -> dict | str:
    """One price row as `apply_prices` takes it, or what is wrong with it."""
    if not isinstance(entry, dict):
        return "is not an object"
    unique = entry.get("unique_name")
    if not isinstance(unique, str) or not unique:
        return "has no unique_name"
    slug = entry.get("slug")
    if not isinstance(slug, str) or not _SLUG.fullmatch(slug):
        return f"of {unique} has the slug {slug!r}"
    if entry.get("kind") not in catalogue.KINDS:
        return f"of {unique} has the kind {entry.get('kind')!r}"
    if not _whole(entry.get("max_rank")):
        return f"of {unique} has the max_rank {entry.get('max_rank')!r}"
    for key in ("rank0_min", "max_min"):
        if entry.get(key) is not None and not _whole(entry[key]):
            return f"of {unique} has the {key} {entry[key]!r}"
    for key in ("rank0_count", "max_count"):
        if not _whole(entry.get(key)):
            return f"of {unique} has the {key} {entry.get(key)!r}"
    if _time(entry.get("fetched_at")) is None:
        return f"of {unique} has the fetched_at {entry.get('fetched_at')!r}"
    name = entry.get("name")
    if name is not None and not isinstance(name, str):
        return f"of {unique} has the name {name!r}"
    return dict(entry)


def load(path) -> Transfer:
    """Read a file. `TransferError` where it is not one of this format; a row
    that cannot be taken is left out and named in `problems`."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise TransferError(f"The file cannot be read: {exc.strerror or exc}.") from None
    except (ValueError, RecursionError):
        raise TransferError("The file is not JSON.") from None
    if not isinstance(data, dict) or data.get("format") != FORMAT:
        raise TransferError(f'The file is not of the format "{FORMAT}".')
    if type(data.get("version")) is not int or data["version"] != VERSION:
        raise TransferError(f"This version of the tracker reads version {VERSION} "
                            f"of the format, not {data.get('version')!r}.")

    problems: list[str] = []
    held: dict = {}
    sections = data.get("holdings", {})
    if not isinstance(sections, dict):
        raise TransferError('"holdings" is not an object.')
    for kind, section in sections.items():
        if kind not in catalogue.KINDS:
            raise TransferError(f'"holdings" has the unknown kind {kind!r}.')
        entries = _rows_of(section, f'"holdings.{kind}"')
        complete, read_at = section.get("complete"), section.get("read_at")
        if not isinstance(complete, bool):
            raise TransferError(f'"holdings.{kind}" does not say whether it is '
                                'complete (true or false).')
        if read_at is not None and _time(read_at) is None:
            raise TransferError(f'"holdings.{kind}" has the read_at {read_at!r}, '
                                'which is not a time.')
        rows: dict = {}
        for number, entry in enumerate(entries, 1):
            found = _holding(entry)
            if not isinstance(found, str) and found[0] in rows:
                found = f"of {found[0][0]} names a rank a second time"
            if isinstance(found, str):
                problems.append(f"{kind} row {number} {found}")
            else:
                rows[found[0]] = found[1]
        held[kind] = {"complete": complete, "read_at": read_at, "rows": rows}

    prices: list = []
    written_at = None
    if "prices" in data:
        entries = _rows_of(data["prices"], '"prices"')
        written_at = data["prices"].get("written_at")
        if written_at is not None and _time(written_at) is None:
            raise TransferError(f'"prices" has the written_at {written_at!r}, '
                                'which is not a time.')
        seen: set[str] = set()
        for number, entry in enumerate(entries, 1):
            found = _price(entry)
            if not isinstance(found, str) and found["unique_name"] in seen:
                found = f"of {found['unique_name']} is there a second time"
            if isinstance(found, str):
                problems.append(f"price row {number} {found}")
            else:
                seen.add(found["unique_name"])
                prices.append(found)
    return Transfer(held, prices, written_at, problems)


# -- prices ------------------------------------------------------------------
def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


class _Priced(NamedTuple):
    row: dict
    thing: dict          # name, kind, max_rank, special of the catalogue row
    new_thing: bool      # the catalogue does not have it yet
    slug: str            # the listed one, where the market list has the thing
    listed: bool
    fetched_at: str
    newer: bool          # no price is stored, or an older one
    unique: str          # the thing it goes to: the row's, or its twin
    alias: str | None    # the row's id, where it is only another name of it


def _price_plan(connection: sqlite3.Connection, rows: list[dict]):
    """What `apply_prices` does with `rows`: (those it can place, the
    (unique_name, sentence) of those it cannot, how many are of a thing no
    price is kept for)."""
    now = _now()
    placed, refused, ignored = [], [], 0
    named = {row["unique_name"] for row in rows}
    taken: set[str] = set()
    for row in rows:
        unique = catalogue.resolve(connection, row["unique_name"])
        found = catalogue.get(connection, unique)
        if found is None or found["origin"] == "market":
            name = found["name"] if found else (row.get("name") or "").strip()

            def on_list(other):
                entry = market.listed(connection, other)
                return (other in named or other in taken
                        or entry is not None and entry["slug"] != row["slug"])

            twin = (name and catalogue.path_special(unique) is None
                    and market.twin(connection, unique, name, row["kind"],
                                    on_list))
            if twin:
                taken.add(twin)
                unique = twin
                found = catalogue.get(connection, twin)
        if found is not None:
            thing = dict(found)
            if thing["kind"] != row["kind"]:
                refused.append((unique, f"{thing['name']} is not of the kind "
                                        f"{row['kind']!r}"))
                continue
        else:
            name = (row.get("name") or "").strip()
            if not name:
                refused.append((unique, f"unknown mod or arcane, and the price "
                                        f"row has no name: {unique}"))
                continue
            thing = market.market_thing(unique, name, row["kind"],
                                        row["max_rank"])._asdict()
        if thing["special"] not in market.PRICED_SPECIALS:
            ignored += 1
            continue
        alias = row["unique_name"] if unique != row["unique_name"] else None
        listed = market.listed(connection, unique)
        old_entry = listed or (alias and market.listed(connection, alias))
        slug = old_entry["slug"] if old_entry else row["slug"]
        fetched_at = min(holdings.stored_time(row["fetched_at"]), now)
        stored = connection.execute(
            "SELECT fetched_at FROM upgrade_prices WHERE slug = ?",
            (slug,)).fetchone()
        old = stored["fetched_at"] if stored else None
        newer = old is None or old > now or old < fetched_at
        placed.append(_Priced(row, thing, found is None, slug,
                              listed is not None, fetched_at, newer, unique,
                              alias))
    return placed, refused, ignored


def apply_prices(connection: sqlite3.Connection, rows: list[dict],
                 origin: str) -> int:
    """Store the prices of `rows` that are newer than the stored ones, and
    return how many. `origin` is `file` or `shipped`.

    A thing the catalogue lacks is added as one only the market knows, and one
    the market list lacks is put on it. When the last request failed before the
    price was fetched, the price answers it.
    """
    placed, _, _ = _price_plan(connection, rows)
    written = 0
    with connection:
        for found in placed:
            row, thing = found.row, found.thing
            unique = found.unique
            if found.alias:
                market.adopt(connection, found.alias, unique)
            if found.new_thing:
                catalogue.write(connection, [catalogue.Upgrade(**thing)])
            if not found.listed:
                market.list_thing(connection, unique, found.slug, thing["kind"],
                                  row["max_rank"])
            if not found.newer:
                continue
            connection.execute(
                "INSERT INTO upgrade_prices(slug, rank0_min, rank0_count, "
                "max_min, max_count, fetched_at, origin, state) "
                "VALUES(?,?,?,?,?,?,?, 'ok') "
                "ON CONFLICT(slug) DO UPDATE SET rank0_min=excluded.rank0_min, "
                "rank0_count=excluded.rank0_count, max_min=excluded.max_min, "
                "max_count=excluded.max_count, fetched_at=excluded.fetched_at, "
                "origin=excluded.origin, state=CASE WHEN "
                "upgrade_prices.tried_at IS NULL OR "
                "upgrade_prices.tried_at <= excluded.fetched_at THEN 'ok' "
                "ELSE upgrade_prices.state END",
                (found.slug, row.get("rank0_min"), row["rank0_count"],
                 row.get("max_min"), row["max_count"], found.fetched_at, origin))
            written += 1
        if any(found.new_thing for found in placed):
            catalogue.retire_curated(connection)
    return written


def _file_time(stored: str) -> str:
    return stored.replace(" ", "T") + "Z"


def write_prices(connection: sqlite3.Connection, path) -> int:
    """Write the fetched prices of the database to `path`, and say how many.

    A price nobody asked for, and one whose last request failed, is left out;
    an answer without any seller is a price like every other. `fetched_at`
    names only the day: the file that ships is public, and the minutes would
    show when the machine that asked was running.
    """
    rows = []
    for found in connection.execute(
            "SELECT m.unique_name, m.slug, m.kind, m.max_rank, u.name, "
            "p.rank0_min, p.rank0_count, p.max_min, p.max_count, p.fetched_at "
            "FROM market_upgrades m JOIN upgrade_prices p ON p.slug = m.slug "
            "LEFT JOIN upgrades u ON u.unique_name = m.unique_name "
            "WHERE p.fetched_at IS NOT NULL AND p.state = 'ok' "
            "ORDER BY m.unique_name"):
        row = dict(found)
        if row["name"] is None:
            del row["name"]
        row["rank0_count"] = row["rank0_count"] or 0
        row["max_count"] = row["max_count"] or 0
        row["fetched_at"] = _file_time(row["fetched_at"][:10] + " 00:00:00")
        rows.append(row)
    lines = ",\n".join("  " + json.dumps(row, ensure_ascii=False) for row in rows)
    text = (f'{{"format": "{FORMAT}", "version": {VERSION},\n'
            f' "prices": {{"written_at": "{_file_time(_now())}", "rows": ['
            + (f"\n{lines}\n" if rows else "") + "]}}\n")
    write_whole(path, text)
    return len(rows)


def load_shipped(connection: sqlite3.Connection) -> int:
    """Take in the prices the release brought, once for each such file, and
    return how many were stored. A missing or empty file is none."""
    if not SHIPPED_FILE.is_file():
        return 0
    transfer = load(SHIPPED_FILE)
    if not transfer.prices:
        return 0
    stamp = transfer.written_at or ""
    known = connection.execute(
        "SELECT value FROM meta WHERE key = ?", (SHIPPED_KEY,)).fetchone()
    if known is not None and known[0] == stamp:
        return 0
    written = apply_prices(connection, transfer.prices, "shipped")
    connection.execute("INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)",
                       (SHIPPED_KEY, stamp))
    connection.commit()
    return written


def load_shipped_at_start(cfg) -> None:
    """`load_shipped` on the configured database, for a program that is
    starting. Never raises; without prices to bring it opens nothing."""
    from wft.data import db

    try:
        if not SHIPPED_FILE.is_file() or not load(SHIPPED_FILE).prices:
            return
        connection = db.connect(cfg.db_path)
        try:
            load_shipped(connection)
        finally:
            connection.close()
    except Exception as exc:  # noqa: BLE001 - a start must not fail over this
        logfile.limited("upgrades: the prices that came with the program could "
                        f"not be read: {type(exc).__name__}: {exc}")


# -- holdings ----------------------------------------------------------------
def _checked(connection: sqlite3.Connection, transfer: Transfer):
    """(kind -> rows that can be written, unknown unique_names, sentences for
    what cannot be written for another reason, id -> the twin it is about to
    become an alias of).

    A thing only the file's prices know counts as known: the prices are
    applied first and bring it. The same for an id the file's prices name as
    another thing's. Rows that come to the same thing and rank are added up.
    """
    placed, refused, _ = _price_plan(connection, transfer.prices)
    brought = {found.unique: found.thing
               for found in placed if found.new_thing}
    aliases = {found.alias: found.unique for found in placed if found.alias}
    unknown: dict[str, None] = {}
    blocking = list(transfer.problems)
    taken: dict = {}
    for unique, sentence in refused:
        if catalogue.get(connection, unique) is None:
            unknown[unique] = None
        else:
            blocking.append(sentence)
    for kind, section in transfer.holdings.items():
        rows = taken[kind] = {}
        for (unique, rank), count in section["rows"].items():
            unique = aliases.get(unique) or catalogue.resolve(connection, unique)
            thing = catalogue.get(connection, unique) or brought.get(unique)
            if thing is None:
                unknown[unique] = None
                continue
            if thing["kind"] != kind:
                blocking.append(f"{thing['name']} is not of the kind {kind!r}")
            elif rank > thing["max_rank"]:
                blocking.append(f"{thing['name']} has no rank {rank} "
                                f"(0 to {thing['max_rank']})")
            elif count or section["complete"]:
                # An incomplete file only adds: a 0 in it takes nothing away.
                rows[(unique, rank)] = rows.get((unique, rank), 0) + count
    return taken, list(unknown), blocking, aliases


def preview(connection: sqlite3.Connection, transfer: Transfer) -> dict:
    """What applying `transfer` would do; nothing is written.

    `new`, `changed`, `zeroed` and `unchanged` count rows of the holdings (one
    thing at one rank). `prices_newer` would be stored, `prices_older` are not
    newer than what is there, `prices_ignored` are of things no price is kept
    for. `unknown` names what the catalogue does not have. `problems` are all
    sentences that stand against writing, `blocking` those among them that are
    not about an unknown name.
    """
    taken, unknown, blocking, aliases = _checked(connection, transfer)
    # What is held under an id before it gives way to its twin is the twin's
    # by the time the holdings are written.
    moving = {old: new for old, new in aliases.items()
              if holdings.held(connection, old)}
    counts = dict.fromkeys(("new", "changed", "zeroed", "unchanged"), 0)
    for kind, rows in taken.items():
        wanted = holdings.wanted_rows(connection, kind, rows,
                                      transfer.holdings[kind]["complete"])
        for (unique, rank), count in wanted.items():
            if unique in moving:
                continue
            before = sum(holdings.held(connection, name).get(rank, 0)
                         for name in (unique, *(old for old, new in moving.items()
                                                if new == unique)))
            if count == before:
                counts["unchanged"] += 1
            else:
                counts["new" if not before else
                       "zeroed" if not count else "changed"] += 1
    placed, _, ignored = _price_plan(connection, transfer.prices)
    newer = sum(found.newer for found in placed)
    return {**counts, "prices_newer": newer,
            "prices_older": len(placed) - newer, "prices_ignored": ignored,
            "unknown": unknown, "blocking": blocking,
            "problems": blocking + [f"unknown mod or arcane: {unique}"
                                    for unique in unknown]}


def apply_holdings(connection: sqlite3.Connection, transfer: Transfer,
                   source: str) -> list[int]:
    """Write the holdings, one import for each kind, and return their ids.

    Rows of unknown things are left out. Anything else that is wrong is a
    `TransferError` and nothing is written: a complete reading with a row
    missing would set what it names to 0. Apply the prices first, so that
    what only they know is there.
    """
    taken, _, blocking, _ = _checked(connection, transfer)
    if blocking:
        raise TransferError(blocking[0])
    return [holdings.write_reading(
                connection, kind, rows,
                complete=transfer.holdings[kind]["complete"], source=source,
                read_at=transfer.holdings[kind]["read_at"])
            for kind, rows in taken.items()]


def write_holdings(connection: sqlite3.Connection, path) -> int:
    """Write the mods and arcanes held to `path`, and say how many rows.

    Each kind is a complete section: what it does not name is not held, also
    where nothing of the kind is. `written_at` stands beside `holdings`, where
    `load` passes over it.
    """
    sections = []
    total = 0
    for kind in catalogue.KINDS:
        things = {row["unique_name"]: row
                  for row in catalogue.all_of(connection, kind)}
        rows = []
        for unique, ranks in sorted(holdings.all_held(connection, kind).items()):
            for rank, count in sorted(ranks.items()):
                rows.append({
                    "unique_name": unique, "name": things[unique]["name"],
                    "rank": None if rank == holdings.UNKNOWN_RANK else rank,
                    "count": count, "max_rank": things[unique]["max_rank"]})
        total += len(rows)
        head = {"complete": True}
        read_at = holdings.totals(connection, kind).read_at
        if read_at is not None:
            head["read_at"] = _file_time(read_at)
        lines = ",\n".join("   " + json.dumps(row, ensure_ascii=False)
                           for row in rows)
        sections.append(f'  "{kind}": {json.dumps(head)[:-1]}, "rows": ['
                        + (f"\n{lines}\n  " if rows else "") + "]}")
    write_whole(path, (f'{{"format": "{FORMAT}", "version": {VERSION},\n'
                       f' "written_at": "{_file_time(_now())}",\n'
                       ' "holdings": {\n' + ",\n".join(sections) + "}}\n"))
    return total


# -- what is there -----------------------------------------------------------
def price_summary(connection: sqlite3.Connection) -> dict:
    """The stored prices: how many of each origin, the oldest and the newest
    time they are from, and the `written_at` of the shipped file taken in."""
    by_origin = {row[0]: row[1] for row in connection.execute(
        "SELECT origin, COUNT(*) FROM upgrade_prices "
        "WHERE fetched_at IS NOT NULL GROUP BY origin ORDER BY origin")}
    oldest, newest = connection.execute(
        "SELECT MIN(fetched_at), MAX(fetched_at) FROM upgrade_prices").fetchone()
    shipped = connection.execute(
        "SELECT value FROM meta WHERE key = ?", (SHIPPED_KEY,)).fetchone()
    return {"by_origin": by_origin, "oldest": oldest, "newest": newest,
            "shipped": shipped[0] if shipped else None}
