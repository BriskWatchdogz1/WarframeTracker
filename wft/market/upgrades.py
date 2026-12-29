"""What warframe.market asks for mods and arcanes, unranked and at maximum rank.

A mod is traded at rank 0 or at its highest rank and nowhere between, and one
list of standing orders holds both, so one request per thing gives two prices.
The addresses, the throttle and the memory of a refusal are those of
`wft.market.client`. Nothing here asks by itself: `next_due` says what would be
next, `fetch` asks for it.

Times are UTC as SQLite's `datetime('now')` writes them, as in `market_prices`.
"""
from __future__ import annotations

import contextlib
import datetime
import math
import sqlite3
from typing import NamedTuple

from wft.i18n import msg
from wft.market import client
from wft.upgrades import catalogue

#: The sellers whose offer counts: one who can be traded with at once.
SELLER_STATUS = ("ingame",)
#: The most requests a minute a rotation through the prices may send. Fixed in
#: the code on purpose: it is what keeps the tool a light guest of the market,
#: so no setting raises it.
MAX_PER_MINUTE = 10
#: The least the field in Settings offers. A config file may name less.
MIN_PER_MINUTE = 1
#: How long a stored price is kept before it is asked for again, in days, and
#: the range a setting is held to.
HOLD_DAYS = 7
HOLD_DAYS_MIN = 3
HOLD_DAYS_MAX = 21
#: The most requests one press of a page's price button sends. A press is a
#: decision about a number one can take in, and a list can hold more than a
#: thousand rows; the rotation gets the rest, or another press does.
BUTTON_MOST = 100
#: The least hours the rotation takes `sources.market_pause_hours` and
#: `sources.market_catalogue_max_age_hours` for: it asks by itself, so a tiny
#: value would have it ask again after a refusal, or for the whole item list,
#: at every tick. The buttons of the pages read both settings as they are.
ROTATION_PAUSE_HOURS_MIN = 1
ROTATION_LIST_HOURS_MIN = 1
#: The `meta` key with the time a rotation last sent a request (UTC).
ASKED_STAMP = "market_rotation_asked_at"
#: A rotation asks once this share of its interval has passed since any
#: rotation on the database asked. Under 1, for the inexact timer and the
#: whole seconds of the stored time.
TURN_SHARE = 0.75
#: Kinds of special things the market list keeps for prices: what is traded, and
#: two whose price is shown though nothing of them is counted as spare.
PRICED_SPECIALS = (*catalogue.TRADED_SPECIALS, "requiem", "operator")
#: The `meta` key with the time a rotation last asked for the item list (UTC).
LIST_TRIED_STAMP = "market_rotation_list_at"


def enabled(cfg) -> bool:
    """`sources.market_rotation`. On only for a real `true`, which is also the
    default; anything else counts as off."""
    value = cfg.get("sources.market_rotation", True) if cfg is not None else True
    return value is True


def rotation_pause_hours(cfg) -> float:
    """`client.pause_hours` for the rotation, at least
    `ROTATION_PAUSE_HOURS_MIN`."""
    return max(client.pause_hours(cfg), ROTATION_PAUSE_HOURS_MIN)


def rotation_list_hours(cfg) -> float:
    """`client.catalogue_max_age` for the rotation, at least
    `ROTATION_LIST_HOURS_MIN`."""
    return max(client.catalogue_max_age(cfg), ROTATION_LIST_HOURS_MIN)


def per_minute(cfg) -> float:
    """`sources.market_rotation_per_minute`, above 0 and at most
    `MAX_PER_MINUTE`; 1 for anything that is not a positive number."""
    return client._positive(cfg, "sources.market_rotation_per_minute", 1,
                            MAX_PER_MINUTE)


def hold_days(cfg) -> float:
    """`sources.market_rotation_hold_days`, within `HOLD_DAYS_MIN` and
    `HOLD_DAYS_MAX`; `HOLD_DAYS` for anything that is not a positive number."""
    return max(client._positive(cfg, "sources.market_rotation_hold_days",
                                HOLD_DAYS, HOLD_DAYS_MAX), HOLD_DAYS_MIN)


class Offers(NamedTuple):
    rank0_min: int | None    # cheapest counting seller of an unranked copy
    rank0_count: int
    max_min: int | None      # and of one at maximum rank
    max_count: int


def read_offers(payload: dict, max_rank: int) -> Offers:
    """The two prices in an answer of `/orders/item/{slug}`.

    Only sell orders of sellers in `SELLER_STATUS` count. An order without a
    rank is an unranked one. A thing without ranks has no price at maximum rank.
    An answer without a list of orders is a `MarketError`: nobody selling is
    an empty list, and the two must not be stored alike.
    """
    orders = payload.get("data")
    if isinstance(orders, dict):
        orders = orders.get("orders")
    if not isinstance(orders, list):
        raise client.MarketError(msg("warframe.market sent no list of orders"))
    unranked: list[int] = []
    ranked: list[int] = []
    for order in orders:
        if not isinstance(order, dict) or order.get("type") != "sell":
            continue
        user = order.get("user")
        if not isinstance(user, dict) or user.get("status") not in SELLER_STATUS:
            continue
        platinum = order.get("platinum")
        if (isinstance(platinum, bool) or not isinstance(platinum, (int, float))
                or not math.isfinite(platinum)):
            continue
        rank = order.get("rank")
        if rank is None or rank == 0:
            unranked.append(int(platinum))
        elif max_rank > 0 and rank == max_rank:
            ranked.append(int(platinum))
    return Offers(min(unranked, default=None), len(unranked),
                  min(ranked, default=None), len(ranked))


def _from_list(row: dict) -> catalogue.Upgrade | None:
    """An entry of the market's item list as a catalogue row, or None where it
    is no mod or arcane with a `gameRef`, a name and ranks."""
    ref, max_rank = row.get("gameRef"), row.get("maxRank")
    if not ref or isinstance(max_rank, bool) or not isinstance(max_rank, int):
        return None
    tags = set(row.get("tags") or [])
    if "arcane_enhancement" in tags:
        kind = "arcane"
    elif "mod" in tags and not tags & {"riven", "locator"}:
        kind = "mod"
    else:
        return None
    english = (row.get("i18n") or {}).get("en") or {}
    name = (english.get("name") or row.get("name") or "").strip()
    if not name:
        return None
    return market_thing(ref, name, kind, max_rank)


def market_thing(unique_name: str, name: str, kind: str,
                 max_rank: int) -> catalogue.Upgrade:
    """The catalogue row of a thing only the market knows."""
    return catalogue.Upgrade(unique_name, name, kind, max_rank, None, None,
                             catalogue.path_special(unique_name), "market")


def list_thing(connection: sqlite3.Connection, unique_name: str, slug: str,
               kind: str, max_rank: int) -> None:
    """Put one thing on the stored market list, or renew its entry."""
    connection.execute(
        "INSERT INTO market_upgrades(unique_name, slug, kind, max_rank) "
        "VALUES(?,?,?,?) ON CONFLICT(unique_name) DO UPDATE SET "
        "slug=excluded.slug, kind=excluded.kind, max_rank=excluded.max_rank",
        (unique_name, slug, kind, max_rank))


def twin(connection: sqlite3.Connection, unique_name: str, name: str,
         kind: str, on_list) -> str | None:
    """The thing of the game data a market entry under another id belongs to,
    or None.

    The market names some things by an id of its own. Where the export has
    exactly one ordinary thing of that kind and name (case aside) which is not
    on the market's list itself (`on_list(unique_name)`), the entry is its.
    """
    found = [unique for unique, other in connection.execute(
        "SELECT unique_name, name FROM upgrades WHERE kind = ? AND special IS "
        "NULL AND origin = 'export' AND unique_name != ?", (kind, unique_name))
        if other.casefold() == name.casefold() and not on_list(unique)]
    return found[0] if len(found) == 1 else None


def adopt(connection: sqlite3.Connection, unique_name: str,
          twin_name: str) -> None:
    """Give an entry under an id of the market's own to its `twin`, and keep
    that id as an alias of it. What was held and journalled under the id moves
    there, a row only the market knew goes, and the price stays with the
    listing's slug. The caller commits."""
    from wft.upgrades import holdings

    rows_as = connection.row_factory
    connection.row_factory = sqlite3.Row
    try:
        holdings.move(connection, unique_name, twin_name)
    finally:
        connection.row_factory = rows_as
    for table in ("market_upgrades", "upgrades"):
        connection.execute(f"DELETE FROM {table} WHERE unique_name = ?",
                           (unique_name,))
    connection.execute("INSERT OR REPLACE INTO upgrade_aliases(alias, "
                       "unique_name) VALUES(?, ?)", (unique_name, twin_name))


def keep_listed(connection: sqlite3.Connection, rows: list[dict]) -> int:
    """Store the mods and arcanes of the market's item list, and say how many.

    Joined on `gameRef` like the parts. A mod or arcane the catalogue does not
    know goes into it as one of `origin` market, unless it has a `twin`, which
    then takes the entry. The caller commits, so that
    the whole list is one transaction. Rows are added and renewed, never
    removed, save curated ones the list catches up with.
    """
    known = {row["unique_name"]: row for row in connection.execute(
        "SELECT unique_name, kind, max_rank, special, origin FROM upgrades")}
    written = 0
    refs = {row.get("gameRef") for row in rows}
    taken: set[str] = set()
    for row in rows:
        thing = known.get(row.get("gameRef"))
        slug = row.get("slug")
        if not slug:
            continue
        if thing is None or thing["origin"] == "market":
            made = _from_list(row)
            other = None
            if made is not None and made.special is None:
                other = twin(connection, made.unique_name, made.name, made.kind,
                             lambda unique: unique in refs or unique in taken)
            if other is not None:
                adopt(connection, made.unique_name, other)
                known.pop(made.unique_name, None)
                taken.add(other)
                thing = known[other]
            elif made is not None:
                catalogue.write(connection, [made])
                thing = known[made.unique_name] = made._asdict()
        if thing is None or thing["special"] not in PRICED_SPECIALS:
            continue
        max_rank = row.get("maxRank")
        if isinstance(max_rank, bool) or not isinstance(max_rank, int):
            max_rank = thing["max_rank"]
        list_thing(connection, thing["unique_name"], slug, thing["kind"],
                   max_rank)
        written += 1
    catalogue.retire_curated(connection)
    return written


def listed(connection: sqlite3.Connection,
           unique_name: str) -> sqlite3.Row | None:
    """The market's entry for one mod or arcane, or None where it has none."""
    return connection.execute(
        "SELECT * FROM market_upgrades WHERE unique_name = ?",
        (unique_name,)).fetchone()


def stored(connection: sqlite3.Connection,
           unique_name: str) -> sqlite3.Row | None:
    """The row of `upgrade_prices` for one thing, or None.

    A row can be there without a price (`fetched_at` NULL), where the only
    requests so far failed.
    """
    return connection.execute(
        "SELECT p.* FROM market_upgrades m JOIN upgrade_prices p "
        "ON p.slug = m.slug WHERE m.unique_name = ?",
        (unique_name,)).fetchone()


def _younger(stamp: str | None, seconds: float) -> bool:
    """Whether a stored time is less than `seconds` ago. One in the future,
    written while the system clock was ahead, is not, as in `client`."""
    try:
        then = datetime.datetime.fromisoformat(stamp)
    except (TypeError, ValueError):
        return False
    if then.tzinfo is None:
        then = then.replace(tzinfo=datetime.timezone.utc)
    age = datetime.datetime.now(datetime.timezone.utc) - then
    # The stored time has whole seconds, so "just now" can be a second ahead.
    return -1 <= age.total_seconds() < seconds


def is_old(price: sqlite3.Row | None, days: float) -> bool:
    """Whether there is no price, or one kept longer than `days`."""
    return price is None or not _younger(price["fetched_at"], days * 86400)


def wants_asking(price: sqlite3.Row | None, days: float,
                 retry_hours: float) -> bool:
    """Whether a page's price button asks for this row: no price or an old one,
    and not a thing the market said a moment ago it does not list."""
    if not is_old(price, days):
        return False
    return not (price is not None and price["state"] == "unlisted"
                and _younger(price["tried_at"], retry_hours * 3600))


def button_choice(rows, days: float, retry_hours: float) -> list[str]:
    """The unique names one press of a price button asks for: of the `rows`
    that `wants_asking`, those without a price first, then the oldest, ties in
    the order given; at most `BUTTON_MOST`."""
    due = [row for row in rows if wants_asking(row.price, days, retry_hours)]
    due.sort(key=lambda row: (row.price["fetched_at"] if row.price else None)
             or "")
    return [row.unique_name for row in due[:BUTTON_MOST]]


def _mark_failed(connection: sqlite3.Connection, slug: str,
                 state: str) -> None:
    """Note a request that brought no price, leaving the old price as it is.

    A database that cannot take the note is no error here, as in
    `client._stamp`: what the market answered matters more to the caller.
    """
    try:
        connection.execute(
            "INSERT INTO upgrade_prices(slug, tried_at, state) "
            "VALUES(?, datetime('now'), ?) ON CONFLICT(slug) DO UPDATE SET "
            "tried_at=excluded.tried_at, state=excluded.state", (slug, state))
        connection.commit()
    except sqlite3.Error:
        with contextlib.suppress(sqlite3.Error):
            connection.rollback()


def fetch(connection: sqlite3.Connection, unique_name: str,
          timeout: float = client.TIMEOUT) -> sqlite3.Row | None:
    """Ask for one thing's orders, store both prices and return the row.

    None where the market does not list the thing: nothing is asked for one
    that is not in the stored list, and a 404 is noted. A refusal and a missing
    connection say nothing about the thing, so they leave its row alone. Every
    error but the 404 is passed on.
    """
    entry = listed(connection, unique_name)
    if entry is None:
        return None
    slug = entry["slug"]
    try:
        offers = read_offers(
            client._ask(connection, f"/orders/item/{slug}", timeout),
            entry["max_rank"])
    except (client.MarketRefused, client.MarketUnreachable):
        raise
    except Exception as exc:
        if isinstance(exc, client.MarketError) and exc.code == 404:
            _mark_failed(connection, slug, "unlisted")
            return None
        _mark_failed(connection, slug, "error")
        raise
    with connection:
        connection.execute(
            "INSERT INTO upgrade_prices(slug, rank0_min, rank0_count, max_min, "
            "max_count, fetched_at, origin, tried_at, state) "
            "VALUES(?,?,?,?,?, datetime('now'), 'market', datetime('now'), 'ok') "
            "ON CONFLICT(slug) DO UPDATE SET rank0_min=excluded.rank0_min, "
            "rank0_count=excluded.rank0_count, max_min=excluded.max_min, "
            "max_count=excluded.max_count, fetched_at=excluded.fetched_at, "
            "origin=excluded.origin, tried_at=excluded.tried_at, "
            "state=excluded.state", (slug, *offers))
    return stored(connection, unique_name)


class Due(NamedTuple):
    unique_name: str
    slug: str
    max_rank: int


def list_wanted(connection: sqlite3.Connection, max_age_hours: float) -> bool:
    """Whether a rotation should ask for the market's item list: none of the
    mods and arcanes is on the stored one, or it is older than `max_age_hours`
    and something held is not on it. At most once in that time, whether or not
    the request succeeded (`note_list_tried`). Not before there is game data,
    which the list is joined to."""
    if client._stamp_is_young(connection, LIST_TRIED_STAMP, max_age_hours):
        return False
    if connection.execute("SELECT 1 FROM items LIMIT 1").fetchone() is None:
        return False
    if connection.execute(
            "SELECT 1 FROM market_upgrades LIMIT 1").fetchone() is None:
        return True
    if client._stamp_is_young(connection, client.CATALOGUE_STAMP,
                              max_age_hours):
        return False
    priced = [special for special in PRICED_SPECIALS if special is not None]
    return connection.execute(
        "SELECT 1 FROM owned_upgrades o "
        "JOIN upgrades u ON u.unique_name = o.unique_name "
        "LEFT JOIN market_upgrades m ON m.unique_name = o.unique_name "
        "WHERE o.count > 0 AND m.unique_name IS NULL "
        f"AND (u.special IS NULL OR u.special IN ({','.join('?' * len(priced))})) "
        "LIMIT 1", priced).fetchone() is not None


def note_list_tried(connection: sqlite3.Connection) -> None:
    """Remember that the item list is being asked for now."""
    client._stamp(connection, LIST_TRIED_STAMP)


def claim_turn(connection: sqlite3.Connection, interval_seconds: float,
               now: datetime.datetime | None = None) -> bool:
    """Whether a rotation with this interval may send a request now, and if so
    note that it does.

    Two programs on one database run a rotation each; this keeps them to the
    pace of one. Reading and writing are one transaction that shuts out other
    writers. A stored time in the future, written while the system clock was
    ahead, holds nothing back. A database that cannot take the note means no
    request, and one another writer holds is not waited for: this runs on the
    thread of the interface, and the next tick asks again.
    """
    try:
        waited = connection.execute("PRAGMA busy_timeout").fetchone()[0]
        connection.execute("PRAGMA busy_timeout = 0")
        try:
            connection.execute("BEGIN IMMEDIATE")
        finally:
            connection.execute(f"PRAGMA busy_timeout = {int(waited)}")
        # Read after the lock: a time another program just wrote is not ahead.
        now = now or datetime.datetime.now(datetime.timezone.utc)
        row = connection.execute("SELECT value FROM meta WHERE key = ?",
                                 (ASKED_STAMP,)).fetchone()
        try:
            then = datetime.datetime.fromisoformat(row[0]).replace(
                tzinfo=datetime.timezone.utc)
        except (TypeError, ValueError):
            then = None
        if (then is not None and 0 <= (now - then).total_seconds()
                < interval_seconds * TURN_SHARE):
            connection.rollback()
            return False
        connection.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)",
            (ASKED_STAMP, now.astimezone(datetime.timezone.utc)
             .strftime("%Y-%m-%d %H:%M:%S")))
        connection.commit()
        return True
    except sqlite3.Error:
        with contextlib.suppress(sqlite3.Error):
            connection.rollback()
        return False


def listed_count(connection: sqlite3.Connection) -> int:
    """How many mods and arcanes the stored market list has."""
    return connection.execute(
        "SELECT COUNT(*) FROM market_upgrades").fetchone()[0]


def newest_fetched(connection: sqlite3.Connection) -> sqlite3.Row | None:
    """`name` and `fetched_at` of the price asked for last, or None. Prices
    that came with a release or from a file do not count."""
    return connection.execute(
        "SELECT u.name, p.fetched_at FROM upgrade_prices p "
        "JOIN market_upgrades m ON m.slug = p.slug "
        "JOIN upgrades u ON u.unique_name = m.unique_name "
        "WHERE p.origin = 'market' AND p.fetched_at IS NOT NULL "
        "ORDER BY p.fetched_at DESC, p.rowid DESC LIMIT 1").fetchone()


def _old_prices(connection: sqlite3.Connection, days: float) -> list[sqlite3.Row]:
    """Every listed thing whose price `is_old`, the next to ask for first:
    what is held before what is not, in each the oldest price first and a
    thing without one before all."""
    rows = connection.execute(
        "SELECT m.unique_name, m.slug, m.max_rank, p.fetched_at, p.tried_at, "
        "p.state FROM market_upgrades m "
        "LEFT JOIN upgrade_prices p ON p.slug = m.slug "
        "ORDER BY EXISTS(SELECT 1 FROM owned_upgrades o "
        "WHERE o.unique_name = m.unique_name AND o.count > 0) DESC, "
        "p.fetched_at IS NOT NULL, p.fetched_at, m.unique_name").fetchall()
    return [row for row in rows if is_old(row, days)]


def next_due(connection: sqlite3.Connection, days: float,
             retry_hours: float) -> Due | None:
    """The thing to ask for next, or None while there is nothing to do.

    One whose last request failed (404 or an error) waits `retry_hours`.
    """
    for row in _old_prices(connection, days):
        if (row["state"] not in (None, "ok")
                and _younger(row["tried_at"], retry_hours * 3600)):
            continue
        return Due(row["unique_name"], row["slug"], row["max_rank"])
    return None


def due_count(connection: sqlite3.Connection, days: float) -> int:
    """How many listed things have no price or an old one, those waiting after
    a failed request included."""
    return len(_old_prices(connection, days))
