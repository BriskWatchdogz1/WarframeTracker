"""Asking warframe.market what a set is worth.

Two calls, and they are not the same kind of call.

The catalogue — every tradable thing and its market name — is one request for
about four thousand entries, and it changes when Digital Extremes ships an
update. It is fetched rarely and stored.

Prices are per item and go stale in a day. They are fetched only for the sets
the player is actually looking at, which on a typical shelf is a handful, and
never without being asked.

The join is on `gameRef`, which is the `/Lotus/...` identifier this database
already uses as its primary key. The market publishes it, so nothing here
matches on names — the same reason the vault status joins the way it does. A
name is a label; an identifier is a fact.

**On rate limits.** The public limit is three requests a second. This module
sends at most two, and never fetches anything it was not asked for. That is
not politeness for its own sake: measuring a rate limit on a Warframe service
can get a player locked out of the game, and being wrong here costs them
something the tool cannot give back.

**On their rules** (docs.warframe.market/docs/rules/overview), which this
follows deliberately rather than by accident:

* *Identify your application.* A named agent (`wft.USER_AGENT`), never a
  browser string. They ask for it so unfamiliar traffic can be placed instead of
  blocked.
* *Do not clone warframe.market.* This shows a price beside a set the player
  already owns and offers no browsing, no search and no order placement. It
  answers "what is the pile on my shelf worth", which is a question their site
  cannot answer because it does not know the player's shelf.
* *Be careful with requests.* Cached for hours, fetched only on a button, and
  only for the rows on screen.
* *No trade bots.* Nothing here places, edits or answers an order.
"""
from __future__ import annotations

import json
import sqlite3
import time
import urllib.error
import urllib.request
from typing import NamedTuple

BASE = "https://api.warframe.market/v2"

#: The shared agent string, wft.USER_AGENT, sent on every request. The market's
#: rules ask for a dedicated, descriptive agent that names the project, and
#: forbid disguising a tool as a browser: undefined browser-like traffic is
#: expensive for them to investigate and easy to mistake for a scraper.
from wft import USER_AGENT  # noqa: E402,F401

#: Seconds between requests. The documented limit is three a second; this is
#: two, which keeps a margin to the limit because a ban would hit the player's
#: account.
MIN_INTERVAL = 0.5

TIMEOUT = 20

#: How long a price is worth reusing. Prices move within a day and the section
#: that shows them is opened far more often than that.
FRESH_HOURS = 6

#: The `meta` key with the time the item list was last stored (UTC).
CATALOGUE_STAMP = "market_catalogue_at"

#: How old the stored item list may be before a lookup that meets a part
#: missing from it asks for the list again. The default of
#: `sources.market_catalogue_max_age_hours`; the list only ever grows when the
#: game does, so a day is plenty and still finds a new Prime the day after the
#: market has listed it.
CATALOGUE_MAX_AGE_HOURS = 24


class MarketError(RuntimeError):
    """The market could not be asked, or did not answer usefully."""


_last_request = 0.0


def _get(path: str) -> dict:
    """One GET against the API, no faster than `MIN_INTERVAL`."""
    global _last_request

    wait = MIN_INTERVAL - (time.monotonic() - _last_request)
    if wait > 0:
        time.sleep(wait)
    request = urllib.request.Request(
        f"{BASE}{path}", headers={"User-Agent": USER_AGENT,
                                  "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            body = response.read()
    except urllib.error.HTTPError as exc:
        # 429 and 509 are the two the documentation names. Said in the words
        # the caller has to act on rather than as a status code.
        if exc.code in (429, 509):
            raise MarketError(
                "warframe.market is rate-limiting this connection. Wait a "
                "minute before trying again.") from exc
        raise MarketError(f"warframe.market answered {exc.code}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise MarketError(f"could not reach warframe.market: {exc}") from exc
    finally:
        _last_request = time.monotonic()

    try:
        payload = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        raise MarketError("warframe.market sent something that is not "
                          "JSON") from exc
    if payload.get("error"):
        raise MarketError(str(payload["error"]))
    return payload


def refresh_catalogue(connection: sqlite3.Connection) -> int:
    """Fetch the item list and store what joins to this database.

    Everything the market knows, filtered down to what is already here. The
    rest is mods, rivens and arcanes, which this tool does not track and would
    only be rows nothing ever reads.
    """
    payload = _get("/items")
    rows = payload.get("data") or []
    if not rows:
        raise MarketError("the item list came back empty")

    known = {row[0] for row in connection.execute(
        "SELECT unique_name FROM items UNION SELECT unique_name FROM parts")}
    written = 0
    for row in rows:
        ref = row.get("gameRef")
        if not ref or ref not in known:
            continue
        connection.execute(
            "INSERT INTO market_items(unique_name, slug, item_id, is_set, ducats) "
            "VALUES(?,?,?,?,?) ON CONFLICT(unique_name) DO UPDATE SET "
            "slug=excluded.slug, item_id=excluded.item_id, "
            "is_set=excluded.is_set, ducats=excluded.ducats",
            (ref, row["slug"], row.get("id") or "",
             int("set" in (row.get("tags") or [])), row.get("ducats")))
        written += 1
    connection.execute(
        "INSERT OR REPLACE INTO meta(key, value) VALUES(?, datetime('now'))",
        (CATALOGUE_STAMP,))
    connection.commit()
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
    row = connection.execute(
        "SELECT value > datetime('now', ?) FROM meta WHERE key = ?",
        (f"-{float(max_age_hours)} hours", CATALOGUE_STAMP)).fetchone()
    return row is None or not row[0]


def catalogue_max_age(cfg) -> float:
    """`sources.market_catalogue_max_age_hours`, or the default when it is not
    a positive number."""
    value = cfg.get("sources.market_catalogue_max_age_hours",
                    CATALOGUE_MAX_AGE_HOURS) if cfg is not None else None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return CATALOGUE_MAX_AGE_HOURS
    return value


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


def cached_price(connection: sqlite3.Connection, slug: str,
                 max_age_hours: int = FRESH_HOURS) -> sqlite3.Row | None:
    """The stored price for a slug, if it is recent enough to quote."""
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ? "
        "AND fetched_at > datetime('now', ?)",
        (slug, f"-{max_age_hours} hours")).fetchone()


def stored_price(connection: sqlite3.Connection, slug: str) -> sqlite3.Row | None:
    """The last stored price for a slug, whatever its age.

    `cached_price` answers "may this be quoted as current"; this answers "what
    was the last thing the market said", for lists that show the price with its
    age instead of hiding it. Nothing here reaches the network.
    """
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ?", (slug,)).fetchone()


#: What a lookup would do about one row, as `lookup_plan` says it.
ASK = "ask"              # traded, no price from the last FRESH_HOURS
UNKNOWN = "unknown"      # not in the stored item list, and the list is old
UNTRADED = "untraded"    # not in an item list recent enough to trust
CURRENT = "current"      # traded, priced within FRESH_HOURS


class LookupPlan(NamedTuple):
    """What "Look up platinum prices" would do for a list of rows.

    The button, its count and the trading pages' line about parts without a
    price all read this, so the line can never promise a lookup the button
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
                catalogue_max_age_hours: float = CATALOGUE_MAX_AGE_HOURS
                ) -> LookupPlan:
    """Sort rows into asked, unknown, untraded and current.

    A row with no slug is unknown while the stored item list is old
    (`catalogue_is_old`): the lookup fetches the list once, and a part the
    game added after the last fetch gets its slug. Against a recent list the
    same row is untraded - Forma, quest blueprints - and costs nothing.
    """
    old = None
    states, pending, seen = {}, [], {}
    for unique in uniques:
        if unique in states:
            continue
        slug = slug_for(connection, unique)
        if slug is None:
            if old is None:
                old = catalogue_is_old(connection, catalogue_max_age_hours)
            states[unique] = UNKNOWN if old else UNTRADED
            if old:
                pending.append(unique)
            continue
        if slug not in seen:
            seen[slug] = (ASK if cached_price(connection, slug) is None
                          else CURRENT)
            if seen[slug] == ASK:
                pending.append(unique)
        states[unique] = seen[slug]
    return LookupPlan(states, pending, bool(old))


def unpriced(connection: sqlite3.Connection, uniques: list[str]) -> list[str]:
    """The rows with a slug a lookup would actually spend a request on.

    Everything already answered within `FRESH_HOURS` is skipped, and rows the
    market does not trade - Forma and quest blueprints - have no slug to ask
    about. On a typical shelf that turns forty-eight parts into forty-six
    questions the first time and none at all for the next six hours, which is
    the difference between a button that can be pressed and one a player learns to avoid.

    One row per slug, so two names for the same listing cost one request.
    The rows of `lookup_plan` that already have a slug; the button adds the
    unknown ones.
    """
    plan = lookup_plan(connection, uniques)
    return [u for u in plan.pending if plan.states[u] == ASK]


def fetch_price(connection: sqlite3.Connection, slug: str) -> sqlite3.Row:
    """The top orders for one slug, stored and returned.

    `sell_min` is what the cheapest seller is asking, which is the price to
    undercut or match. `buy_max` is what somebody is already offering, which
    is what a sale is worth right now without waiting. They are different
    questions and the answer to "what is this worth" is usually between them.
    """
    payload = _get(f"/orders/item/{slug}/top")
    data = payload.get("data") or {}
    sells = [o["platinum"] for o in data.get("sell", [])
             if o.get("platinum") is not None]
    buys = [o["platinum"] for o in data.get("buy", [])
            if o.get("platinum") is not None]
    connection.execute(
        "INSERT INTO market_prices(slug, sell_min, buy_max, sell_count, "
        "fetched_at) VALUES(?,?,?,?,datetime('now')) "
        "ON CONFLICT(slug) DO UPDATE SET sell_min=excluded.sell_min, "
        "buy_max=excluded.buy_max, sell_count=excluded.sell_count, "
        "fetched_at=excluded.fetched_at",
        (slug, min(sells) if sells else None, max(buys) if buys else None,
         len(sells)))
    connection.commit()
    return connection.execute(
        "SELECT * FROM market_prices WHERE slug = ?", (slug,)).fetchone()


def price_for(connection: sqlite3.Connection, unique_name: str,
              fetch: bool = False) -> sqlite3.Row | None:
    """The price for one tracked thing, from the cache or from the market.

    `fetch` is off by default on purpose. Every screen that shows a price
    would otherwise fetch it, and a page built four times in a minute would
    spend four requests on an answer that has not changed.
    """
    slug = slug_for(connection, unique_name)
    if slug is None:
        return None
    cached = cached_price(connection, slug)
    if cached is not None or not fetch:
        return cached
    return fetch_price(connection, slug)
