"""Asking warframe.market what a set is worth.

Two calls, and they are not the same kind of call. (The reward screen adds a
third, how often a part was sold, `fetch_sold`.)

The catalogue — every tradable thing and its market name — is one request for
about four thousand entries, and it changes when Digital Extremes ships an
update. It is fetched rarely and stored.

Prices of parts and sets are per item and count as current for a configured
time, seven days by default (`sources.market_price_max_age_hours`), on every
page alike. They are fetched only for the rows the player is actually
looking at, after a press of a button or of the reward hotkey.

Prices of mods and arcanes (`wft.market.upgrades`) are also asked for by
themselves, by a rotation that runs while the tracker is open
(`ui.workers.price_rotation`): one request per thing, what is held first, at
most `sources.market_rotation_per_minute` a minute (never above 10), each price
kept for `sources.market_rotation_hold_days` days. `sources.market_rotation`
switches it off, and Settings shows all three.

The join is on `gameRef`, which is the `/Lotus/...` identifier this database
already uses as its primary key. The market publishes it, so nothing here
matches on names — the same reason the vault status joins the way it does. A
name is a label; an identifier is a fact.

**On rate limits.** The public limit is three requests a second. This module
sends at most two, from all threads together, and the only thing it asks for
unprompted is the rotation above, which has a visible switch. That is not politeness for its own sake: measuring a rate
limit on a Warframe service can get a player locked out of the game, and being
wrong here costs them something the tool cannot give back.

**On their rules** (docs.warframe.market/docs/rules/overview), which this
follows deliberately rather than by accident:

* *Identify your application.* A named agent (`wft.USER_AGENT`), never a
  browser string. They ask for it so unfamiliar traffic can be placed instead of
  blocked.
* *Do not clone warframe.market.* This shows a price beside a set the player
  already owns and offers no browsing, no search and no order placement. It
  answers "what is the pile on my shelf worth", which is a question their site
  cannot answer because it does not know the player's shelf.
* *Be careful with requests.* Cached for days; parts and sets fetched only
  when the player presses something, and only for the rows on screen; mods and
  arcanes slowly, one at a time, and not at all while nothing is old.
* *No trade bots.* Nothing here places, edits or answers an order.
"""
from __future__ import annotations

import contextlib
import datetime
import http.client
import json
import math
import sqlite3
import statistics
import threading
import time
import urllib.error
import urllib.request
from typing import NamedTuple

BASE = "https://api.warframe.market/v2"
#: The older API, for the one thing v2 has no address for: how often a listing
#: was sold, `/items/{slug}/statistics`.
STATISTICS_BASE = "https://api.warframe.market/v1"

#: The shared agent string, wft.USER_AGENT, sent on every request. The market's
#: rules ask for a dedicated, descriptive agent that names the project, and
#: forbid disguising a tool as a browser: undefined browser-like traffic is
#: expensive for them to investigate and easy to mistake for a scraper.
from wft import USER_AGENT  # noqa: E402,F401
from wft import net  # noqa: E402
from wft.i18n import figure, msg, msgn  # noqa: E402

#: Seconds between requests. The documented limit is three a second; this is
#: two, which keeps a margin to the limit because a ban would hit the player's
#: account.
MIN_INTERVAL = 0.5

#: Seconds one request may take when nobody is waiting on a countdown.
TIMEOUT = 20
#: The largest answer read; the item list, the largest, is a few MiB.
MAX_BYTES = 32 << 20

#: How long a price counts as current, in hours: seven days. The default of
#: `sources.market_price_max_age_hours`. Only "Refresh all prices" asks for a
#: current price again.
PRICE_MAX_AGE_HOURS = 168

#: How old a price has to be, in hours, before "Refresh all prices" asks for it
#: again although it still counts as current. The default of
#: `sources.market_refresh_min_age_hours`. Never 0: pressing the button twice in
#: a row must not send the same requests twice.
REFRESH_MIN_AGE_HOURS = 1

#: Seconds one request of the reward screen's lookup may take. The default of
#: `sources.market_reward_timeout_seconds`; the choice there lasts about 15.
REWARD_TIMEOUT = 5

#: Hours the reward screen and "Refresh all prices" ask nothing after a refusal,
#: and the reward screen does not ask for the item list after that failed. The
#: default of `sources.market_pause_hours`.
PAUSE_HOURS = 6

#: The longest age or pause a setting can name, ten years. Beyond the range of
#: its dates SQLite answers NULL, and then nothing would ever be current.
MAX_HOURS = 87600

#: The answers that mean "stop asking", not "try this one again": a login asked
#: for, forbidden, conflict, and the two rate limits the documentation names.
REFUSED_CODES = (401, 403, 409, 429, 509)

#: The `meta` keys with the time of the last refusal and of the last failed
#: item list (UTC).
REFUSED_STAMP = "market_refused_at"
CATALOGUE_FAILED_STAMP = "market_catalogue_failed_at"
#: And of the last statistics address or answer that was of no use.
STATISTICS_FAILED_STAMP = "market_statistics_failed_at"

#: The days of the statistics that are added up.
SOLD_DAYS = 30
#: Sales a day from which a part is often sold, and below which it is rarely
#: sold. The defaults of `sources.market_often_sold_per_day` and
#: `sources.market_rarely_sold_per_day`: about the top quarter and the bottom
#: fifth of the Prime parts.
OFTEN_SOLD_PER_DAY = 37
RARELY_SOLD_PER_DAY = 9

#: The `meta` key with the time the item list was last stored (UTC).
CATALOGUE_STAMP = "market_catalogue_at"

#: How old the stored item list may be before a lookup that meets a part
#: missing from it asks for the list again. The default of
#: `sources.market_catalogue_max_age_hours`; the list only ever grows when the
#: game does, so a day is plenty and still finds a new Prime the day after the
#: market has listed it.
CATALOGUE_MAX_AGE_HOURS = 24


class MarketError(RuntimeError):
    """The market could not be asked, or did not answer usefully.

    `code` is the HTTP status when there was one, else None.
    """

    def __init__(self, message: str = "", code: int | None = None):
        super().__init__(message)
        self.code = code


class MarketRefused(MarketError):
    """The market answered with one of `REFUSED_CODES`: stop asking."""


class MarketUnreachable(MarketError):
    """No answer came at all: the connection, not what was asked for."""


#: The throttle, shared by every thread that asks: the time (monotonic) from
#: which the next request may start. The lock guards that number only. It is
#: never held while sleeping or while a request runs, because the interface
#: thread takes it too and would freeze for as long.
_slot_lock = threading.Lock()
_next_slot = 0.0

#: When this process was last refused (`clock`), or None. Kept beside the
#: stamp in the database, so a refusal counts even when that write failed.
_refused_at: float | None = None


def clock() -> float:
    """Seconds that also pass while the computer sleeps. `time.monotonic` stands
    still then on Linux, and a pause of hours would last for days."""
    return time.clock_gettime(time.CLOCK_BOOTTIME)


def today() -> datetime.date:
    """The day it is for the market, whose statistics are by UTC days."""
    return datetime.datetime.now(datetime.timezone.utc).date()


def wait_for_turn() -> None:
    """Sleep until the next request may start, without reserving it.

    For the interface thread, which looks for a click on Stop between this wait
    and the request. `_get` still waits itself when another thread was faster.
    """
    with _slot_lock:
        wait = _next_slot - time.monotonic()
    if wait > 0:
        time.sleep(wait)


def _wait_for_slot() -> None:
    """Return when this thread may send, having reserved the interval after it."""
    global _next_slot

    while True:
        with _slot_lock:
            now = time.monotonic()
            if now >= _next_slot:
                _next_slot = now + MIN_INTERVAL
                return
            wait = _next_slot - now
        time.sleep(wait)


def _get(path: str, timeout: float = TIMEOUT, base: str = BASE) -> dict:
    """One GET against the API, no faster than `MIN_INTERVAL`, from any thread."""
    global _next_slot

    _wait_for_slot()
    request = urllib.request.Request(
        f"{base}{path}", headers={"User-Agent": USER_AGENT,
                                  "Accept": "application/json"})
    try:
        with net.recorded(request.full_url, "market") as made, \
                urllib.request.urlopen(request, timeout=timeout) as response:
            body = net.read_capped(response, MAX_BYTES)
            made.got(response, body)
    except urllib.error.HTTPError as exc:
        # 429 and 509 are the two the documentation names. For how long nothing
        # is asked now is a setting, so the caller says that.
        if exc.code in (429, 509):
            raise MarketRefused(
                msg("warframe.market is rate-limiting this connection ({code}).",
                    code=exc.code),
                exc.code) from exc
        if exc.code in REFUSED_CODES:
            raise MarketRefused(
                msg("warframe.market refused the request ({code}).",
                    code=exc.code),
                exc.code) from exc
        raise MarketError(msg("warframe.market answered {code}", code=exc.code),
                          exc.code) from exc
    except (urllib.error.URLError, TimeoutError, OSError,
            http.client.HTTPException) as exc:
        raise MarketUnreachable(net.reason(exc, "warframe.market")) from exc
    finally:
        # The interval counts from the end of a request as well as from its
        # start, so a slow answer is not followed at once by the next question.
        with _slot_lock:
            _next_slot = max(_next_slot, time.monotonic() + MIN_INTERVAL)

    try:
        payload = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        raise MarketError(msg("warframe.market sent something that is not "
                              "JSON")) from exc
    if payload.get("error"):
        raise MarketError(str(payload["error"]))
    return payload


def _stamp(connection: sqlite3.Connection, key: str) -> None:
    """Store the present time under a `meta` key, and commit.

    A note for later, so a database that cannot take it (locked, read-only) is
    no error here: the caller is already dealing with a worse one. The rollback
    ends the transaction the failed write opened, which would otherwise keep a
    lock on the database for as long as the connection lives.
    """
    try:
        connection.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, datetime('now'))",
            (key,))
        connection.commit()
    except sqlite3.Error:
        with contextlib.suppress(sqlite3.Error):
            connection.rollback()


def _stamp_is_young(connection: sqlite3.Connection, key: str,
                    hours: float) -> bool:
    """Whether the time under a `meta` key is less than `hours` ago. A time in
    the future, written while the system clock was ahead, is not."""
    row = connection.execute(
        "SELECT value > datetime('now', ?) AND value <= datetime('now') "
        "FROM meta WHERE key = ?",
        (f"-{float(hours)} hours", key)).fetchone()
    return row is not None and bool(row[0])


def _ask(connection: sqlite3.Connection, path: str, timeout: float,
         base: str = BASE) -> dict:
    """`_get`, remembering a refusal before passing it on.

    The memory of this process first, the database second: a locked database
    must neither hide the refusal nor lose it.
    """
    global _refused_at

    try:
        return _get(path, timeout=timeout, base=base)
    except MarketRefused:
        _refused_at = clock()
        _stamp(connection, REFUSED_STAMP)
        raise


def paused(connection: sqlite3.Connection, hours: float = PAUSE_HOURS) -> bool:
    """Whether the market refused a request less than `hours` ago.

    Read by the lookup that starts by itself from the hotkey, and by "Refresh
    all prices", which asks for prices the player already has. "Look up platinum
    prices" does not read it: pressing that is a decision about the prices that
    are missing. A refusal that comes after the press ends both (`last_refusal`).
    """
    if _refused_at is not None and clock() - _refused_at < hours * 3600:
        return True
    return _stamp_is_young(connection, REFUSED_STAMP, hours)


def last_refusal() -> float | None:
    """When any thread of this process was last refused (`clock`), or None. A
    run of requests that sees this change has to end."""
    return _refused_at


def catalogue_failed(connection: sqlite3.Connection,
                     hours: float = PAUSE_HOURS) -> bool:
    """Whether fetching the item list failed less than `hours` ago."""
    return _stamp_is_young(connection, CATALOGUE_FAILED_STAMP, hours)


def statistics_failed(connection: sqlite3.Connection,
                      hours: float = PAUSE_HOURS) -> bool:
    """Whether the sales statistics were of no use less than `hours` ago."""
    return _stamp_is_young(connection, STATISTICS_FAILED_STAMP, hours)


def refresh_catalogue(connection: sqlite3.Connection,
                      timeout: float = TIMEOUT) -> int:
    """Fetch the item list and store what joins to this database.

    Everything the market knows, filtered down to what is already here: parts
    and items, whose number is returned, and beside them the mods and arcanes
    of the catalogue, which gains the ones only the market knows
    (`wft.market.upgrades.keep_listed`). The rest would only
    be rows nothing ever reads.

    A list of which nothing joins is an error like an empty one: stored as a
    success it would be asked for again at once, because the table stays empty.
    Any error leaves the stored list as it was, and no transaction open.
    """
    payload = _ask(connection, "/items", timeout)
    rows = payload.get("data") or []
    if not rows:
        raise MarketError(msg("the item list came back empty"))

    known = {row[0] for row in connection.execute(
        "SELECT unique_name FROM items UNION SELECT unique_name FROM parts")}
    written = 0
    with connection:                     # commits, or rolls back on any error
        for row in rows:
            ref = row.get("gameRef")
            if not ref or ref not in known:
                continue
            connection.execute(
                "INSERT INTO market_items(unique_name, slug, item_id, is_set, "
                "ducats) VALUES(?,?,?,?,?) ON CONFLICT(unique_name) DO UPDATE SET "
                "slug=excluded.slug, item_id=excluded.item_id, "
                "is_set=excluded.is_set, ducats=excluded.ducats",
                (ref, row["slug"], row.get("id") or "",
                 int("set" in (row.get("tags") or [])), row.get("ducats")))
            written += 1
        if not written:
            raise MarketError(msg("nothing in warframe.market's item list "
                                  "matches the stored game data"))
        # Imported here: that module is built on this one.
        from wft.market import upgrades

        upgrades.keep_listed(connection, rows)
        # Not `_stamp`: this one belongs to the rows above, and a failure to
        # write it is a failure of the whole refresh.
        connection.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, datetime('now'))",
            (CATALOGUE_STAMP,))
    return written


def catalogue_is_old(connection: sqlite3.Connection,
                     max_age_hours: float = CATALOGUE_MAX_AGE_HOURS) -> bool:
    """Whether the stored item list may be asked for again.

    Empty, or never stamped, or older than `max_age_hours`. A database whose
    list was stored before the stamp existed counts as old: nothing says how
    old it is, and the one that prompted the stamp was missing Kullervo Prime.
    """
    if connection.execute("SELECT 1 FROM market_items LIMIT 1").fetchone() is None:
        return True
    return not _stamp_is_young(connection, CATALOGUE_STAMP, max_age_hours)


def _positive(cfg, key: str, default: float, limit: float) -> float:
    """A setting that has to be a positive number: `default` when it is not
    one (or `cfg` is None), at most `limit`."""
    value = cfg.get(key, default) if cfg is not None else default
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    if isinstance(value, float) and not math.isfinite(value):
        return default
    return min(value, limit) if value > 0 else default


def catalogue_max_age(cfg) -> float:
    """`sources.market_catalogue_max_age_hours`: how old the item list may be."""
    return _positive(cfg, "sources.market_catalogue_max_age_hours",
                     CATALOGUE_MAX_AGE_HOURS, MAX_HOURS)


def price_max_age(cfg) -> float:
    """`sources.market_price_max_age_hours`: how long a price is current."""
    return _positive(cfg, "sources.market_price_max_age_hours",
                     PRICE_MAX_AGE_HOURS, MAX_HOURS)


def refresh_min_age(cfg) -> float:
    """`sources.market_refresh_min_age_hours`: how old a price has to be for
    "Refresh all prices". Never above `price_max_age`, or the button that asks
    for more would ask for less than the other one."""
    return min(_positive(cfg, "sources.market_refresh_min_age_hours",
                         REFRESH_MIN_AGE_HOURS, MAX_HOURS), price_max_age(cfg))


def pause_hours(cfg) -> float:
    """`sources.market_pause_hours`: how long `paused` and `catalogue_failed`
    look back."""
    return _positive(cfg, "sources.market_pause_hours", PAUSE_HOURS, MAX_HOURS)


def reward_timeout(cfg) -> float:
    """`sources.market_reward_timeout_seconds`, never above `TIMEOUT`."""
    return _positive(cfg, "sources.market_reward_timeout_seconds",
                     REWARD_TIMEOUT, TIMEOUT)


def _count(cfg, key: str, default: float) -> float:
    """A setting that has to be a number from 0 up, else `default`."""
    value = cfg.get(key, default) if cfg is not None else default
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    if isinstance(value, float) and not math.isfinite(value):
        return default
    return value if value >= 0 else default


def sold_thresholds(cfg) -> tuple:
    """(often, rarely) in sales a day: `sources.market_often_sold_per_day` and
    `sources.market_rarely_sold_per_day`. Both defaults when the first is not
    above the second, or a part could be both."""
    often = _count(cfg, "sources.market_often_sold_per_day", OFTEN_SOLD_PER_DAY)
    rarely = _count(cfg, "sources.market_rarely_sold_per_day",
                    RARELY_SOLD_PER_DAY)
    if often <= rarely:
        return OFTEN_SOLD_PER_DAY, RARELY_SOLD_PER_DAY
    return often, rarely


def hours_words(hours: float, dative: bool = False) -> str:
    """"7 days" for whole days from two up, else "30 hours". `dative` is for a
    sentence whose translation needs that case; English is the same."""
    if hours >= 48 and hours % 24 == 0:
        days = f"{hours / 24:.0f}"
        if dative:
            return msg("{count} days", context="dative", count=days)
        return msg("{count} days", count=days)
    count = figure(hours, "g")
    if dative:
        return msgn("{count} hour", "{count} hours", hours, context="dative",
                    count=count)
    return msgn("{count} hour", "{count} hours", hours, count=count)


def slug_for(connection: sqlite3.Connection, unique_name: str) -> str | None:
    """The market's name for one tracked thing, under any of its spellings.

    The alias group is the point. A Warframe component is two rows in this
    database - `BaruukPrimeChassisComponent` is what the inventory holds and
    `BaruukPrimeChassisBlueprint` is what a relic drops - and the market
    publishes its `gameRef` as the blueprint. Asking with the component name
    alone found nothing, so ten of forty-eight spare parts showed a
    dash where a price exists: every Warframe component held.

    Items are unaffected - they have no aliases - so this costs one extra
    lookup on the rows that were already answered.
    """
    row = connection.execute(
        "SELECT slug FROM market_items WHERE unique_name = ?",
        (unique_name,)).fetchone()
    if row is not None:
        return row["slug"]
    from wft.data.db import alias_group

    for name in alias_group(connection, unique_name)[1:]:
        row = connection.execute(
            "SELECT slug FROM market_items WHERE unique_name = ?",
            (name,)).fetchone()
        if row is not None:
            return row["slug"]
    return None


def _recent_price(connection: sqlite3.Connection, slug: str,
                  max_age_hours: float) -> sqlite3.Row | None:
    """The stored price for a slug, if it was fetched recently enough."""
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ? "
        "AND fetched_at > datetime('now', ?)",
        (slug, f"-{float(max_age_hours)} hours")).fetchone()


def _has_its_median(price: sqlite3.Row) -> bool:
    """Whether a stored price is complete: nobody sells, or the median is of the
    same answer. Read here and not in SQL, because an old database that takes no
    write never got the column."""
    if price["sell_min"] is None:
        return True
    return ("sell_median_at" in price.keys()
            and price["sell_median_at"] == price["fetched_at"])


def cached_price(connection: sqlite3.Connection, slug: str,
                 max_age_hours: float = PRICE_MAX_AGE_HOURS
                 ) -> sqlite3.Row | None:
    """The stored price for a slug, if it is recent enough to quote.

    A price with a seller also needs the median of the same answer. Release
    1.5.2 and older share this database and know nothing of the median: they
    renew `sell_min` and `fetched_at` and leave the median of an earlier day
    beside them, so its own time has to match. A row from before the column
    existed fails the same test and is asked for once more.
    """
    price = _recent_price(connection, slug, max_age_hours)
    return price if price is not None and _has_its_median(price) else None


def is_from_older_version(connection: sqlite3.Connection, slug: str,
                          max_age_hours: float = PRICE_MAX_AGE_HOURS) -> bool:
    """Whether the stored price is recent enough, and not current all the same
    because release 1.5.2 or older wrote it (see `cached_price`)."""
    price = _recent_price(connection, slug, max_age_hours)
    return price is not None and not _has_its_median(price)


def stored_price(connection: sqlite3.Connection, slug: str) -> sqlite3.Row | None:
    """The last stored price for a slug, whatever its age.

    `cached_price` answers "may this be quoted as current"; this answers "what
    was the last thing the market said", for lists that show the price with its
    age instead of hiding it. Nothing here reaches the network.
    """
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ?", (slug,)).fetchone()


#: What a lookup would do about one row, as `lookup_plan` says it.
ASK = "ask"              # traded, no current price (`cached_price`)
UNKNOWN = "unknown"      # not in the stored item list, and the list is old
UNTRADED = "untraded"    # not in an item list recent enough to trust
CURRENT = "current"      # traded, with a current price


class LookupPlan(NamedTuple):
    """What "Look up platinum prices" would do for a list of rows, and with a
    shorter price age what "Refresh all prices" would.

    The buttons, their counts and the trading pages' line about parts without
    a price all read this, so the line can never promise a lookup the button
    will not make. `states` is per row; `pending` is what the button hands to
    the fetch, one row per slug (two names of one listing cost one request)
    plus every unknown row.
    """
    states: dict
    pending: list
    catalogue: bool          # the item list is asked for first

    @property
    def unknown(self) -> list:
        return [u for u in self.pending if self.states[u] == UNKNOWN]


def lookup_plan(connection: sqlite3.Connection, uniques: list[str],
                catalogue_max_age_hours: float = CATALOGUE_MAX_AGE_HOURS,
                price_max_age_hours: float = PRICE_MAX_AGE_HOURS
                ) -> LookupPlan:
    """Sort rows into asked, unknown, untraded and current.

    A row with no slug is unknown while the stored item list is old
    (`catalogue_is_old`): the lookup fetches the list once, and a part the
    game added after the last fetch gets its slug. Against a recent list the
    same row is untraded - Forma, quest blueprints - and costs nothing.

    A reward the tool never counts (`db.is_uncounted`: Kuva, a Riven Sliver)
    is untraded against a list of any age: it is on every other reward screen,
    and new things the market lists later are not of that kind. Only an empty
    list says nothing about it, because a Requiem mod is of that kind and is
    traded.
    """
    from wft.data import db as dbq

    old = listed = None
    states, pending, seen = {}, [], {}
    for unique in uniques:
        if unique in states:
            continue
        slug = slug_for(connection, unique)
        if slug is None:
            if dbq.is_uncounted(connection, unique):
                if listed is None:
                    listed = connection.execute(
                        "SELECT 1 FROM market_items LIMIT 1").fetchone() is not None
                if listed:
                    states[unique] = UNTRADED
                    continue
            if old is None:
                old = catalogue_is_old(connection, catalogue_max_age_hours)
            states[unique] = UNKNOWN if old else UNTRADED
            if old:
                pending.append(unique)
            continue
        if slug not in seen:
            seen[slug] = (ASK if cached_price(connection, slug,
                                              price_max_age_hours) is None
                          else CURRENT)
            if seen[slug] == ASK:
                pending.append(unique)
        states[unique] = seen[slug]
    return LookupPlan(states, pending, bool(old))


def unpriced(connection: sqlite3.Connection, uniques: list[str]) -> list[str]:
    """The rows with a slug a lookup would actually spend a request on.

    Everything with a price from the last `PRICE_MAX_AGE_HOURS` is skipped, and
    rows the market does not trade - Forma and quest blueprints - have no slug
    to ask about. On a typical shelf that turns forty-eight parts into forty-six
    questions the first time and none at all for the next seven days, which is
    the difference between a button that can be pressed and one a player learns
    to avoid.

    One row per slug, so two names for the same listing cost one request.
    The rows of `lookup_plan`, with its default ages, that already have a slug;
    the button adds the unknown ones and reads the configured ages.
    """
    plan = lookup_plan(connection, uniques)
    return [u for u in plan.pending if plan.states[u] == ASK]


def _median(prices: list[int]) -> int | None:
    """The median in whole platinum, a half rounded up; None without prices."""
    return int(statistics.median(prices) + 0.5) if prices else None


def fetch_price(connection: sqlite3.Connection, slug: str,
                timeout: float = TIMEOUT) -> sqlite3.Row:
    """The top orders for one slug, stored and returned.

    `sell_min` is what the cheapest seller is asking, which is the price to
    undercut or match. `buy_max` is what somebody is already offering, which
    is what a sale is worth right now without waiting. They are different
    questions and the answer to "what is this worth" is usually between them.
    `sell_median` is the middle of the asking prices in the same answer, up to
    five, so one seller far below the rest does not set it; `sell_median_at`
    is the time of that answer (see `cached_price`).
    """
    payload = _ask(connection, f"/orders/item/{slug}/top", timeout)
    data = payload.get("data") or {}
    sells = [o["platinum"] for o in data.get("sell", [])
             if o.get("platinum") is not None]
    buys = [o["platinum"] for o in data.get("buy", [])
            if o.get("platinum") is not None]
    with connection:                     # no transaction left open on an error
        connection.execute(
            "INSERT INTO market_prices(slug, sell_min, buy_max, sell_count, "
            "sell_median, sell_median_at, fetched_at) "
            "VALUES(?,?,?,?,?,datetime('now'),datetime('now')) "
            "ON CONFLICT(slug) DO UPDATE SET sell_min=excluded.sell_min, "
            "buy_max=excluded.buy_max, sell_count=excluded.sell_count, "
            "sell_median=excluded.sell_median, "
            "sell_median_at=excluded.sell_median_at, "
            "fetched_at=excluded.fetched_at",
            (slug, min(sells) if sells else None, max(buys) if buys else None,
             len(sells), _median(sells)))
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ?", (slug,)).fetchone()


def stores_sales(price: sqlite3.Row | None) -> bool:
    """Whether a stored price has a place for the sales figure. A database that
    takes no write never got the columns."""
    return price is not None and "sold_at" in price.keys()


def cached_sold(connection: sqlite3.Connection, slug: str,
                max_age_hours: float = PRICE_MAX_AGE_HOURS) -> int | None:
    """The sales of the last `SOLD_DAYS` days, if they were fetched recently
    enough. They have a time of their own (`sold_at`): an older release renews
    the price beside them and leaves them as they were."""
    price = stored_price(connection, slug)
    if not stores_sales(price) or price["sold_at"] is None:
        return None
    row = connection.execute(
        "SELECT sold_30d FROM market_prices WHERE slug = ? "
        "AND sold_at > datetime('now', ?)",
        (slug, f"-{float(max_age_hours)} hours")).fetchone()
    return None if row is None else row["sold_30d"]


def _sold_in(payload) -> int:
    """The sales of the `SOLD_DAYS` calendar days before today in a statistics
    answer. A day without a row had none, and so had a listing without any: a
    part nobody bought for weeks does not keep the figure of its last busy
    month. The newest row is yesterday's as a rule; where it is today's or
    later, the clock of this computer is behind, and the days are counted back
    from that row instead."""
    days = []
    for row in payload["payload"]["statistics_closed"]["90days"]:
        volume = row["volume"]
        if (isinstance(volume, bool) or not isinstance(volume, (int, float))
                or not 0 <= volume < 1e12):
            raise ValueError("volume")
        days.append((datetime.datetime.fromisoformat(row["datetime"]).date(),
                     volume))
    if not days:
        return 0
    newest = max(day for day, _volume in days)
    after = max(today(), newest + datetime.timedelta(days=1))
    return round(sum(volume for day, volume in days
                     if (after - day).days <= SOLD_DAYS))


def fetch_sold(connection: sqlite3.Connection, slug: str,
               timeout: float = TIMEOUT) -> int:
    """How often one listing was sold in the last `SOLD_DAYS` days, stored
    beside its price and returned. Only for a slug that has a stored price.

    An address that is gone, or an answer that cannot be read, is remembered
    (`statistics_failed`): the next one would fare no better. No answer at all,
    and a fault of the server, are not.
    """
    try:
        try:
            payload = _ask(connection, f"/items/{slug}/statistics", timeout,
                           base=STATISTICS_BASE)
            sold = _sold_in(payload)
        except (AttributeError, KeyError, TypeError, ValueError,
                OverflowError) as exc:
            # For the log only.
            raise MarketError("warframe.market sent sales figures that cannot "
                              "be read") from exc
    except (MarketRefused, MarketUnreachable):
        raise
    except MarketError as exc:
        if exc.code is None or exc.code < 500:
            _stamp(connection, STATISTICS_FAILED_STAMP)
        raise
    with connection:                     # no transaction left open on an error
        connection.execute(
            "UPDATE market_prices SET sold_30d = ?, sold_at = datetime('now') "
            "WHERE slug = ?", (sold, slug))
    return sold


def price_for(connection: sqlite3.Connection, unique_name: str,
              fetch: bool = False,
              max_age_hours: float = PRICE_MAX_AGE_HOURS,
              timeout: float = TIMEOUT) -> sqlite3.Row | None:
    """The price for one tracked thing, from the cache or from the market.

    `fetch` is off by default on purpose. Every screen that shows a price
    would otherwise fetch it, and a page built four times in a minute would
    spend four requests on an answer that has not changed.
    """
    slug = slug_for(connection, unique_name)
    if slug is None:
        return None
    cached = cached_price(connection, slug, max_age_hours)
    if cached is not None or not fetch:
        return cached
    return fetch_price(connection, slug, timeout)
