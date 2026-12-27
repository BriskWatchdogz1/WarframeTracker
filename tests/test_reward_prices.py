#!/usr/bin/env python3
"""Prices from warframe.market: age, median, refusals, throttle and timeout.

What the client stores and when it asks again, that it remembers a refusal, and
that all threads together keep the interval between requests.
Then the lookup of the reward screen on top of it: what it asks, in which order,
when it stops, and the line it puts under a reward.
Last what needs Qt, on the offscreen platform: the two buttons of the Ducats and
Trading pages, the worker thread of the reward screen, and leaving the program.
`urllib.request.urlopen` is replaced for the whole run: nothing here reaches a
server.

Run: python3 tests/test_reward_prices.py
"""
from __future__ import annotations

import contextlib
import datetime
import http.client
import io
import json
import math
import os
import pathlib
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

import pin_language  # noqa: E402,F401  the interface in English
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp(prefix="wft-config-")
os.environ["XDG_DATA_HOME"] = tempfile.mkdtemp(prefix="wft-data-")
os.environ["QT_QPA_PLATFORM"] = "offscreen"

from wft import config as config_mod  # noqa: E402
from wft.data import db as dbq  # noqa: E402
from wft.market import client as market  # noqa: E402
from wft.market import reward_prices as RP  # noqa: E402
from wft.relic import score as S  # noqa: E402

problems: list[str] = []


def check(ok, text):
    if not ok:
        problems.append(text)


home = pathlib.Path(tempfile.mkdtemp(prefix="wft-prices-"))

#: Every request, as (path below the API, timeout, monotonic start).
calls: list[tuple] = []
#: What the market answers, by path: a payload, an exception to raise, or a
#: function that returns one of the two.
answers: dict = {}


class _Response:
    def __init__(self, body: bytes):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        return False


def fake_urlopen(request, timeout=None, **_kw):
    path = request.full_url.removeprefix(market.BASE)
    calls.append((path, timeout, time.monotonic()))
    # Sales figures no check scripted: an everyday part, which gets no word.
    answer = (answers.get(path, sales(USUAL)) if path.endswith("/statistics")
              else answers[path])
    if callable(answer):
        answer = answer()
    if isinstance(answer, Exception):
        raise answer
    return _Response(answer if isinstance(answer, bytes)
                     else json.dumps(answer).encode())


urllib.request.urlopen = fake_urlopen
#: Requests answer at once here, so the real interval is only waiting; the
#: check of the throttle sets its own.
market.MIN_INTERVAL = 0.0


def fresh_start() -> None:
    """No request, no refusal and no waiting left over from the check before."""
    calls.clear()
    answers.clear()
    market._refused_at = None
    market._next_slot = 0.0
    RP._turned_down.clear()


def top(slug: str) -> str:
    return f"/orders/item/{slug}/top"


#: The 30 days' sales of a part neither often nor rarely sold.
USUAL = 600


#: The day the statistics are asked on, for every check that does not set one.
TODAY = datetime.date(2001, 4, 1)
market.today = lambda: TODAY


def stats(slug: str) -> str:
    """The statistics address as `calls` holds it: the whole of it, because it
    is not below the API the others are."""
    return f"{market.STATISTICS_BASE}/items/{slug}/statistics"


def sales(*volumes, ago=()) -> dict:
    """A statistics answer: one row per volume, `ago[i]` days before the newest
    (by default one a day, the last one the newest), ascending as the market's.
    The newest is the day before `TODAY`, as in an answer of the market."""
    newest = TODAY - datetime.timedelta(days=1)
    ago = ago or range(len(volumes) - 1, -1, -1)
    return {"payload": {"statistics_closed": {"90days": [
        {"datetime": f"{newest - datetime.timedelta(days=days)}T00:00:00.000+00:00",
         "volume": volume, "median": 6.0}
        for days, volume in zip(ago, volumes)]}}}


def orders(*sells, buys=()) -> dict:
    return {"data": {"sell": [{"platinum": p} for p in sells],
                     "buy": [{"platinum": p} for p in buys]}}


def http_error(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("https://market.invalid", code, "x", {}, None)


_databases = 0


def database() -> sqlite3.Connection:
    global _databases
    _databases += 1
    return dbq.connect(home / f"prices-{_databases}.sqlite")


def listed(conn, unique: str, slug: str) -> None:
    conn.execute("INSERT INTO market_items(unique_name, slug, item_id) VALUES(?,?,?)",
                 (unique, slug, slug))
    conn.commit()


def aged(conn, slug: str, hours: float) -> None:
    """Move a stored price back in time, the median with it."""
    conn.execute("UPDATE market_prices SET fetched_at = datetime('now', ?), "
                 "sell_median_at = datetime('now', ?) WHERE slug = ?",
                 (f"-{hours} hours", f"-{hours} hours", slug))
    conn.commit()


def asks(conn, unique: str) -> int:
    """How many requests `price_for` with fetch sends for this row."""
    before = len(calls)
    market.price_for(conn, unique, fetch=True)
    return len(calls) - before


# --- the median of the sell orders in the answer ---------------------------
fresh_start()
conn = database()
for slug, sells, median in (("one", (45,), 45),
                            ("four", (10, 20, 30, 60), 25),
                            ("half", (10, 20, 21, 60), 21),       # 20.5, rounded up
                            ("five", (90, 10, 40, 30, 20), 30),
                            ("none", (), None)):
    answers[top(slug)] = orders(*sells, buys=(3, 8))
    row = market.fetch_price(conn, slug)
    check(row["sell_median"] == median and row["sell_count"] == len(sells)
          and (row["sell_median"] is None or isinstance(row["sell_median"], int)),
          f"median of {sells}: {row['sell_median']!r}, not {median}")
    check(row["sell_min"] == (min(sells) if sells else None) and row["buy_max"] == 8,
          f"cheapest seller or best bid of {sells}: {tuple(row)}")
    check(row["sell_median_at"] == row["fetched_at"],
          f"{slug}: the median's time is not the answer's")
conn.close()

# --- a database from before the columns gets them, and keeps its rows -------
old_path = home / "old.sqlite"
old = sqlite3.connect(old_path)
old.executescript("""
    CREATE TABLE market_prices (
        slug TEXT PRIMARY KEY, sell_min INTEGER, buy_max INTEGER,
        sell_count INTEGER, fetched_at TEXT NOT NULL DEFAULT (datetime('now')));
    INSERT INTO market_prices(slug, sell_min, buy_max, sell_count)
        VALUES('old_part', 12, 7, 5);
    INSERT INTO market_prices(slug, sell_count) VALUES('old_unsold', 0);
""")
old.close()
conn = dbq.connect(old_path)
columns = {row[1] for row in conn.execute("PRAGMA table_info(market_prices)")}
check({"sell_median", "sell_median_at"} <= columns,
      f"an old database did not get the median columns: {sorted(columns)}")
row = market.stored_price(conn, "old_part")
check(row is not None and row["sell_min"] == 12 and row["buy_max"] == 7
      and row["sell_median"] is None and row["sell_median_at"] is None,
      f"the old row changed: {tuple(row) if row else None}")

# --- a price without its median is asked for once, "no seller" is not -------
fresh_start()
listed(conn, "P:old", "old_part")
listed(conn, "P:unsold", "old_unsold")
answers[top("old_part")] = orders(20, 30, 40)
plan = market.lookup_plan(conn, ["P:old", "P:unsold"])
check(plan.states == {"P:old": market.ASK, "P:unsold": market.CURRENT},
      f"rows from before the median: {plan.states}")
check(asks(conn, "P:old") == 1 and asks(conn, "P:old") == 0
      and asks(conn, "P:unsold") == 0,
      f"rows from before the median asked {[c[0] for c in calls]}")
check(market.stored_price(conn, "old_part")["sell_median"] == 30,
      "the new answer did not bring the median")
# Release 1.5.2 on the same database: its own statement, word for word. The
# stored answer is a day old by then, or both would carry the same second.
aged(conn, "old_part", 24)
check(market.cached_price(conn, "old_part") is not None,
      "a day old price with its median is not current")
conn.execute(
    "INSERT INTO market_prices(slug, sell_min, buy_max, sell_count, "
    "fetched_at) VALUES(?,?,?,?,datetime('now')) "
    "ON CONFLICT(slug) DO UPDATE SET sell_min=excluded.sell_min, "
    "buy_max=excluded.buy_max, sell_count=excluded.sell_count, "
    "fetched_at=excluded.fetched_at", ("old_part", 99, None, 5))
conn.commit()
row = market.stored_price(conn, "old_part")
check(row["sell_min"] == 99 and row["sell_median"] == 30
      and market.cached_price(conn, "old_part") is None,
      "a median older than its price counts as current")
check(market.is_from_older_version(conn, "old_part")
      and not market.is_from_older_version(conn, "old_unsold")
      and not market.is_from_older_version(conn, "never_asked"),
      "which prices an older version stored is told wrongly")
aged(conn, "old_part", 24)
check(not market.is_from_older_version(conn, "old_part", 12),
      "a price too old anyway is blamed on the older version")
conn.close()

# --- an old database that takes no write: prices are read, and it is said ----
fresh_start()
old_path = home / "old-read-only.sqlite"
conn = dbq.connect(old_path)
listed(conn, "P:old", "old_part")
listed(conn, "P:unsold", "old_unsold")
conn.executescript("""
    DROP TABLE market_prices;
    CREATE TABLE market_prices (
        slug TEXT PRIMARY KEY, sell_min INTEGER, buy_max INTEGER,
        sell_count INTEGER, fetched_at TEXT NOT NULL DEFAULT (datetime('now')));
    INSERT INTO market_prices(slug, sell_min, buy_max, sell_count)
        VALUES('old_part', 12, 7, 5);
    INSERT INTO market_prices(slug, sell_count) VALUES('old_unsold', 0);
""")
conn.close()
old_path.chmod(0o444)
said_there = io.StringIO()
with contextlib.redirect_stderr(said_there):
    conn = dbq.connect(old_path)
if os.geteuid() != 0:                           # root writes it all the same
    check("market_prices.sell_median_at" in said_there.getvalue(),
          f"a column that could not be added: {said_there.getvalue()!r}")
check(market.price_for(conn, "P:old") is None
      and market.price_for(conn, "P:unsold") is not None
      and market.lookup_plan(conn, ["P:old", "P:unsold"]).pending == ["P:old"],
      "an old database that takes no write is not read as before")
conn.close()

# --- how long a price is current, and what the settings may say -------------
fresh_start()
conn = database()
listed(conn, "P:week", "week_part")
answers[top("week_part")] = orders(5)
market.fetch_price(conn, "week_part")
aged(conn, "week_part", 100)
check(market.cached_price(conn, "week_part") is not None
      and market.cached_price(conn, "week_part", 168) is not None
      and market.cached_price(conn, "week_part", 72) is None,
      "a price 100 hours old: current at 168 hours and by default, not at 72")
check(market.lookup_plan(conn, ["P:week"]).states["P:week"] == market.CURRENT
      and market.lookup_plan(conn, ["P:week"], price_max_age_hours=72)
      .states["P:week"] == market.ASK
      and market.price_for(conn, "P:week") is not None
      and market.price_for(conn, "P:week", max_age_hours=72) is None,
      "the plan or price_for does not read the age it is given")
check(market.cached_price(conn, "week_part", market.MAX_HOURS) is not None,
      "the longest age a setting can name makes nothing current")

cfg = config_mod.load()
for key, read, default, limit in (
        ("market_price_max_age_hours", market.price_max_age,
         market.PRICE_MAX_AGE_HOURS, market.MAX_HOURS),
        ("market_catalogue_max_age_hours", market.catalogue_max_age,
         market.CATALOGUE_MAX_AGE_HOURS, market.MAX_HOURS),
        ("market_pause_hours", market.pause_hours,
         market.PAUSE_HOURS, market.MAX_HOURS),
        ("market_reward_timeout_seconds", market.reward_timeout,
         market.REWARD_TIMEOUT, market.TIMEOUT)):
    check(cfg.get(f"sources.{key}") == default,
          f"{key}: the example says {cfg.get(f'sources.{key}')!r}, the code {default}")
    check(read(None) == default, f"{key}: no configuration is not the default")
    for bad in (0, -5, "x", True, None, [], math.inf, -math.inf, math.nan):
        cfg.override(f"sources.{key}", bad)
        check(read(cfg) == default, f"{key} = {bad!r} gave {read(cfg)!r}")
    for value, want in ((1.5, 1.5), (3, 3), (99999999, limit), (10 ** 400, limit)):
        cfg.override(f"sources.{key}", value)
        check(read(cfg) == want, f"{key} = {str(value)[:12]} gave {read(cfg)!r}")
check(cfg.get("sources.market_reward_prices") is True and RP.enabled(cfg),
      "the reward screen's lookup is not on by default")
for value in (False, "false", "off", "true", 0, 1, None):
    cfg.override("sources.market_reward_prices", value)
    check(not RP.enabled(cfg), f"market_reward_prices = {value!r} sends requests")
check([market.hours_words(h) for h in (168, 72.0, 48, 24, 30, 1, 1.5, 60)]
      == ["7 days", "3 days", "2 days", "24 hours", "30 hours", "1 hour",
          "1.5 hours", "60 hours"],
      f"hours in words: {[market.hours_words(h) for h in (168, 72.0, 48, 24, 30, 1, 1.5, 60)]}")
conn.close()

# --- "Refresh all prices": the same plan with a short age ---------------------
cfg = config_mod.load()
check(cfg.get("sources.market_refresh_min_age_hours") == market.REFRESH_MIN_AGE_HOURS
      == market.refresh_min_age(cfg) == market.refresh_min_age(None),
      f"the refresh age: the example says "
      f"{cfg.get('sources.market_refresh_min_age_hours')!r}, "
      f"the code {market.REFRESH_MIN_AGE_HOURS}")
for bad in (0, -5, "x", True, None, [], math.inf, -math.inf, math.nan):
    cfg.override("sources.market_refresh_min_age_hours", bad)
    check(market.refresh_min_age(cfg) == market.REFRESH_MIN_AGE_HOURS,
          f"refresh age {bad!r} gave {market.refresh_min_age(cfg)!r}")
for value, longest, want in ((0.5, 168, 0.5), (24, 168, 24), (200, 168, 168),
                             (24, 12, 12), (10 ** 400, 168, 168),
                             (0, 0.25, 0.25)):   # the default is capped as well
    cfg.override("sources.market_refresh_min_age_hours", value)
    cfg.override("sources.market_price_max_age_hours", longest)
    check(market.refresh_min_age(cfg) == want,
          f"refresh age {str(value)[:12]} with prices current for {longest} hours "
          f"gave {market.refresh_min_age(cfg)!r}, not {want}")
fresh_start()
conn = database()
refresh_age = market.refresh_min_age(config_mod.load())
for unique, slug, hours in (("P:two", "two_hours", 2), ("P:ten", "ten_minutes", 1 / 6),
                            ("P:none", "unsold", 2)):
    listed(conn, unique, slug)
    answers[top(slug)] = orders(*(() if slug == "unsold" else (5,)))
    market.fetch_price(conn, slug)
    aged(conn, slug, hours)
listed(conn, "P:two-alias", "two_hours")
rows = ["P:two", "P:two-alias", "P:ten", "P:none"]
check(not market.lookup_plan(conn, rows).pending,
      "prices of today are not current")
plan = market.lookup_plan(conn, rows, price_max_age_hours=refresh_age)
check(plan.pending == ["P:two", "P:none"] and plan.states["P:ten"] == market.CURRENT,
      f"a refresh would ask for {plan.pending}, states {plan.states}")
calls.clear()
for unique in plan.pending:
    market.price_for(conn, unique, fetch=True, max_age_hours=refresh_age)
check([call[0] for call in calls] == [top("two_hours"), top("unsold")],
      f"a refresh asked {[call[0] for call in calls]}")
check(not market.lookup_plan(conn, rows, price_max_age_hours=refresh_age).pending,
      "right after a refresh there is something to refresh")
conn.close()

# --- a refusal is remembered, and by the process when the database cannot ------
fresh_start()
conn = database()
check(not market.paused(conn) and not market.catalogue_failed(conn),
      "a fresh database is paused")
for code in (404, 500, *market.REFUSED_CODES):
    refused = code in market.REFUSED_CODES
    market._refused_at = None
    conn.execute("DELETE FROM meta")
    conn.commit()
    answers[top("any")] = http_error(code)
    try:
        market.fetch_price(conn, "any")
        check(False, f"{code}: no error")
    except market.MarketError as exc:
        check(isinstance(exc, market.MarketRefused) == refused and exc.code == code,
              f"{code}: {type(exc).__name__}, code {exc.code}")
    check(market.paused(conn) == refused, f"{code}: paused is {market.paused(conn)}")
    market._refused_at = None                  # the program was started again
    check(market.paused(conn) == refused, f"{code}: the stamp says {market.paused(conn)}")
answers[top("any")] = http.client.IncompleteRead(b"{")
try:
    market.fetch_price(conn, "any")
    check(False, "an answer cut off raised nothing")
except market.MarketError as exc:
    check("could not reach" in str(exc), f"an answer cut off is told as {exc}")
except http.client.HTTPException as exc:
    check(False, f"an answer cut off is not a MarketError: {exc!r}")
conn.execute("UPDATE meta SET value = datetime('now', '-5 hours') WHERE key = ?",
             (market.REFUSED_STAMP,))
check(market.paused(conn) and not market.paused(conn, 4),
      "the pause does not end after its hours")
conn.execute("UPDATE meta SET value = datetime('now', '+400 hours') WHERE key = ?",
             (market.REFUSED_STAMP,))
check(not market.paused(conn), "a refusal in the future counts as recent")
conn.execute("DELETE FROM meta")
conn.commit()
for code in (429, 509):
    answers[top("any")] = http_error(code)
    try:
        market.fetch_price(conn, "any")
    except market.MarketRefused as exc:
        check(str(exc) == f"warframe.market is rate-limiting this connection ({code}).",
              f"{code} is told as {str(exc)!r}")
conn.execute("DELETE FROM meta")
conn.commit()


class SleepingComputer:
    """`time` for the client on a computer that sleeps: `monotonic` stands still."""
    CLOCK_BOOTTIME = time.CLOCK_BOOTTIME
    slept = 0.0

    def monotonic(self):
        return 1000.0

    def clock_gettime(self, which):
        return 1000.0 + (self.slept if which == self.CLOCK_BOOTTIME else 0.0)


answers[top("any")] = http_error(429)
market._refused_at, market._next_slot = None, 0.0
market.time = SleepingComputer()
try:
    with contextlib.suppress(market.MarketRefused):
        market.fetch_price(conn, "any")
    conn.execute("DELETE FROM meta")            # the memory of the process alone
    conn.commit()
    check(market.paused(conn), "the process does not remember the refusal")
    market.time.slept = (market.PAUSE_HOURS + 1) * 3600
    check(not market.paused(conn), "the pause stands still while the computer sleeps")
finally:
    market.time = time
market._refused_at = None
conn.execute("PRAGMA query_only = 1")          # every write fails from here on
answers["/items"] = http_error(429)
try:
    market.refresh_catalogue(conn)
    check(False, "a refused item list raised nothing")
except market.MarketRefused:
    pass
except sqlite3.Error as exc:
    check(False, f"a database that takes no write hid the refusal: {exc}")
check(market.paused(conn) and not conn.in_transaction
      and conn.execute("SELECT COUNT(*) FROM meta").fetchone()[0] == 0,
      "a refusal without its stamp is forgotten, or left a transaction open")
conn.execute("PRAGMA query_only = 0")
market._stamp(conn, market.CATALOGUE_FAILED_STAMP)
check(market.catalogue_failed(conn), "a failed item list is not remembered")
conn.close()

# --- a reward the tool never counts costs no item list -------------------------
fresh_start()
conn = database()
for unique, category in (("P:kuva", "reward_other"), ("P:new", "warframe")):
    conn.execute("INSERT INTO items(unique_name, name, category) VALUES(?,?,?)",
                 (unique, unique, category))
conn.commit()
check(market.lookup_plan(conn, ["P:kuva"]).states["P:kuva"] == market.UNKNOWN,
      "an empty item list calls a reward untraded")
listed(conn, "P:other", "other_part")          # a list without a stamp: old
plan = market.lookup_plan(conn, ["P:kuva", "P:new"])
check(plan.states == {"P:kuva": market.UNTRADED, "P:new": market.UNKNOWN}
      and plan.unknown == ["P:new"],
      f"an old item list: {plan}")
check(not market.lookup_plan(conn, ["P:kuva"]).catalogue,
      "Kuva alone asks for the item list")
conn.close()

# --- all threads together keep the interval --------------------------------
class TestClock:
    """`time` for the client: sleeping moves it on, nothing waits for real."""
    CLOCK_BOOTTIME = time.CLOCK_BOOTTIME

    def __init__(self):
        self.now = 100.0
        self.lock = threading.Lock()

    def monotonic(self):
        return self.now

    def clock_gettime(self, _which):
        return self.now

    def sleep(self, seconds):
        lock_is_free("sleeping")
        with self.lock:
            self.now += seconds


def lock_is_free(while_: str) -> None:
    """The interface thread takes the lock too, and would freeze for as long."""
    free = market._slot_lock.acquire(timeout=5)
    if free:
        market._slot_lock.release()
    check(free, f"the lock of the throttle is held while {while_}")


def throttled(threads: int, each: int, takes: float = 0.0,
              interval: float = 0.5) -> list:
    """The starts of `each` requests from every thread, which take `takes`."""
    fresh_start()
    clock = TestClock()
    starts: list = []

    def answer():
        with clock.lock:
            starts.append(clock.now)
            clock.now += takes
        lock_is_free("a request runs")
        return {"data": []}

    answers["/items"] = answer
    market.time, market.MIN_INTERVAL = clock, interval
    try:
        running = [threading.Thread(
            target=lambda: [market._get("/items") for _ in range(each)],
            daemon=True) for _ in range(threads)]
        for thread in running:
            thread.start()
        for thread in running:
            thread.join(20)
        check(not any(thread.is_alive() for thread in running),
              "the throttle never let a request go")
    finally:
        market.time, market.MIN_INTERVAL = time, 0.0
    return sorted(starts)


check(throttled(1, 3) == [100.0, 100.5, 101.0],
      f"one thread asks at {throttled(1, 3)}")
check(throttled(1, 3, takes=2.0) == [100.0, 102.5, 105.0],
      f"after an answer that took 2 s: {throttled(1, 3, takes=2.0)}")


class MeetingInterval(float):
    """Holds a thread between finding its turn free and reserving it, until the
    other one is there as well. Under the lock the other never comes, and the
    wait gives up once."""
    both = threading.Barrier(2)

    def __radd__(self, now):
        with contextlib.suppress(threading.BrokenBarrierError):
            self.both.wait(0.3)
        return now + float(self)


starts = throttled(2, 1, interval=MeetingInterval(0.5))
check(len(starts) == 2 and starts[1] - starts[0] >= 0.5,
      f"two threads at once ask at {starts}")
# What the buttons wait for before they look for a click: the turn, unreserved.
fresh_start()
market.time = TestClock()
try:
    market._next_slot = 100.4
    market.wait_for_turn()
    check(abs(market.time.now - 100.4) < 1e-9 and market._next_slot == 100.4,
          f"waiting for the turn ended at {market.time.now}, slot {market._next_slot}")
    market.wait_for_turn()
    check(abs(market.time.now - 100.4) < 1e-9, "a free turn is waited for")
finally:
    market.time = time

# --- the configured timeout reaches the request ----------------------------
fresh_start()
conn = database()
listed(conn, "P:slow", "slow_part")
conn.execute("INSERT INTO items(unique_name, name, category) "
             "VALUES('P:slow', 'Slow', 'warframe')")
conn.commit()
answers[top("slow_part")] = orders(5)
answers["/items"] = {"data": [{"gameRef": "P:slow", "slug": "slow_part"}]}
cfg = config_mod.load()
cfg.override("sources.market_reward_timeout_seconds", 3)
market.price_for(conn, "P:slow", fetch=True, timeout=market.reward_timeout(cfg))
market.refresh_catalogue(conn, market.reward_timeout(cfg))
market.fetch_price(conn, "slow_part")
market.refresh_catalogue(conn)
check([call[:2] for call in calls]
      == [(top("slow_part"), 3), ("/items", 3),
          (top("slow_part"), market.TIMEOUT), ("/items", market.TIMEOUT)],
      f"timeouts at the request: {[call[:2] for call in calls]}")
conn.close()

# --- the lookup of the reward screen ---------------------------------------
_shelves = 0


def shelf(*listings, items=(), list_age: float | None = 1):
    """A configuration over a database of its own, and that database.

    `listings` are (part, slug) in the market's stored item list, `items` are
    (name, category) the game data knows, `list_age` the hours since the list
    was stored (None: never stamped, which counts as old).
    """
    global _shelves
    _shelves += 1
    folder = home / f"shelf-{_shelves}"
    folder.mkdir()
    cfg = config_mod.load()
    cfg.override("paths.data_dir", str(folder))
    conn = dbq.connect(cfg.db_path)
    for unique, category in items:
        conn.execute("INSERT INTO items(unique_name, name, category) "
                     "VALUES(?,?,?)", (unique, unique, category))
    conn.commit()
    for unique, slug in listings:
        listed(conn, unique, slug)
    if list_age is not None:
        stamped(conn, market.CATALOGUE_STAMP, list_age)
    return cfg, conn


def stamped(conn, key: str, hours: float) -> None:
    conn.execute("INSERT OR REPLACE INTO meta(key, value) "
                 "VALUES(?, datetime('now', ?))", (key, f"-{hours} hours"))
    conn.commit()


def ask(cfg, *uniques, **hooks) -> dict:
    """The prices one lookup ends with."""
    return RP.look_up(cfg, 1, list(uniques), **hooks).prices


def paths() -> list[str]:
    return [call[0] for call in calls]


def priced(platinum: int, sold: int | None = USUAL,
           pace: str | None = None) -> RP.RewardPrice:
    return RP.RewardPrice(RP.PRICED, platinum, sold, pace)


UNREACHABLE = RP.RewardPrice(RP.UNREACHABLE)
PAUSED = RP.RewardPrice(RP.PAUSED)
UNTRADED = RP.RewardPrice(RP.UNTRADED)
WAITING = RP.RewardPrice(RP.WAITING)


def reward(position: int, unique: str | None, text: str = "x",
           item: str = "I") -> S.Reward:
    return S.Reward(position=position, raw_text=text, part_unique=unique,
                    name=text, item_name=item if unique else "")


# --- four cards, two of them the same part; two names of one listing --------
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"), ("P:c", "c"))
for slug, price in (("a", 10), ("b", 20), ("c", 30)):
    answers[top(slug)] = orders(price)
cards = S.Verdict([reward(1, "P:a"), reward(2, "P:b"), reward(3, "P:a"),
                   reward(4, "P:c")], None, None, "")
seen: list = []
uniques = RP.uniques_of(cards)
got = RP.look_up(cfg, 7, uniques, value=seen.append)
check(got.press == 7
      and got.prices == {"P:a": priced(10), "P:b": priced(20), "P:c": priced(30)},
      f"three parts on four cards: {got}")
check(paths() == [top("a"), top("b"), top("c"),
                  stats("a"), stats("b"), stats("c")],
      f"three parts on four cards asked {paths()}")
check([sum(p.state == RP.PRICED for p in answer.prices.values())
       for answer in seen] == [0, 1, 2, 3, 3, 3, 3]
      and all(answer.press == 7 for answer in seen),
      f"the prices did not come one by one: {seen}")
check([call[1] for call in calls] == [market.REWARD_TIMEOUT] * 6,
      f"the lookup's timeouts: {[call[1] for call in calls]}")
calls.clear()
seen.clear()
check(RP.look_up(cfg, 8, uniques, value=seen.append).prices == got.prices
      and not calls and seen[0].prices == got.prices,
      f"a second press: {paths()}, first answer {seen[:1]}")
# Stored prices are there before the lookup, without a request.
known = RP.initial(cards, cfg)
check(known == got.prices and not calls,
      f"stored prices before the lookup: {known}, asked {paths()}")
aged(conn, "a", 24 * 8)
check(RP.initial(cards, cfg)["P:a"] == RP.RewardPrice(RP.WAITING),
      "a price that is not current was shown and counted")
conn.close()

fresh_start()
cfg, conn = shelf(("P:blueprint", "chassis"))
conn.execute("INSERT INTO items(unique_name, name, category) "
             "VALUES('I:x', 'X', 'warframe')")
for unique, alias in (("P:blueprint", "P:component"), ("P:component", None)):
    conn.execute("INSERT INTO parts(unique_name, item_unique, name, alias_of) "
                 "VALUES(?, 'I:x', ?, ?)", (unique, unique, alias))
conn.commit()
answers[top("chassis")] = orders(15)
got = ask(cfg, "P:component", "P:blueprint")
check(got == {"P:component": priced(15), "P:blueprint": priced(15)}
      and paths() == [top("chassis"), stats("chassis")],
      f"two names of one listing: {got}, asked {paths()}")
conn.close()

# --- the order: known names, the item list once, then the new names ---------
fresh_start()
cfg, conn = shelf(("P:known", "known"), items=(
    ("P:known", "warframe"), ("P:new", "warframe"), ("P:newer", "weapon"),
    ("P:quest", "weapon")), list_age=None)
answers["/items"] = {"data": [{"gameRef": "P:known", "slug": "known"},
                              {"gameRef": "P:new", "slug": "new"},
                              {"gameRef": "P:newer", "slug": "newer"}]}
answers[top("known")] = orders(1)
answers[top("new")] = orders()
answers[top("newer")] = orders(3)
got = ask(cfg, "P:new", "P:quest", "P:known", "P:newer")
check(paths() == [top("known"), "/items", top("new"), top("newer"),
                  stats("known"), stats("newer")],
      f"the order of the requests: {paths()}")
check(got == {"P:new": RP.RewardPrice(RP.NO_SELLER), "P:quest": UNTRADED,
              "P:known": priced(1), "P:newer": priced(3)},
      f"after the item list: {got}")
conn.close()

# --- what the tool never counts: no item list for it, but a price if listed --
fresh_start()
cfg, conn = shelf(("P:requiem", "requiem"), items=(
    ("P:kuva", "reward_other"), ("P:requiem", "reward_other")), list_age=None)
answers[top("requiem")] = orders(9)
got = ask(cfg, "P:kuva", "P:requiem")
check(got == {"P:kuva": UNTRADED, "P:requiem": priced(9)}
      and paths() == [top("requiem"), stats("requiem")],
      f"Kuva and a Requiem mod with an old list: {got}, asked {paths()}")
conn.close()
fresh_start()
cfg, conn = shelf(items=(("P:kuva", "reward_other"),
                         ("P:requiem", "reward_other")), list_age=None)
answers["/items"] = {"data": [{"gameRef": "P:requiem", "slug": "requiem"}]}
answers[top("requiem")] = orders(9)
got = ask(cfg, "P:kuva", "P:requiem")
check(got == {"P:kuva": UNTRADED, "P:requiem": priced(9)}
      and paths() == ["/items", top("requiem"), stats("requiem")],
      f"the same with an empty list: {got}, asked {paths()}")
conn.close()

# --- an item list that fails is left alone for the pause --------------------
half = {"data": [{"gameRef": "P:one", "slug": "one"}, {"gameRef": "P:two"}]}
for label, answer in (("network", urllib.error.URLError("down")),
                      ("empty", {"data": []}),
                      ("nothing joins", {"data": [{"slug": "one"}]}),
                      ("cut off", http.client.IncompleteRead(b"{")),
                      ("no slug", half)):
    fresh_start()
    cfg, conn = shelf(items=(("P:one", "warframe"), ("P:two", "warframe")))
    answers["/items"] = answer
    said: list = []
    got = ask(cfg, "P:one", report=said.append)
    check(got == {"P:one": UNREACHABLE} and paths() == ["/items"] and len(said) == 1,
          f"item list, {label}: {got}, asked {paths()}, said {said}")
    check(conn.execute("SELECT COUNT(*) FROM market_items").fetchone()[0] == 0,
          f"item list, {label}: a half-stored list was kept")
    got = ask(cfg, "P:one")
    check(got == {"P:one": UNREACHABLE} and paths() == ["/items"],
          f"item list, {label}: the second lookup asked {paths()[1:]}")
    stamped(conn, market.CATALOGUE_FAILED_STAMP, market.PAUSE_HOURS + 1)
    ask(cfg, "P:one")
    check(paths() == ["/items"] * 2,
          f"item list, {label}: after the pause {paths()[1:]}")
    conn.close()

# --- a refusal ends the lookup and pauses the next ones ---------------------
for writable in (True, False):
    label = "refused" if writable else "refused, database takes no stamp"
    fresh_start()
    cfg, conn = shelf(("P:a", "a"), ("P:b", "b"), ("P:c", "c"))
    for slug in "abc":
        answers[top(slug)] = orders(5)
    ask(cfg, "P:a")
    if not writable:
        conn.execute("CREATE TRIGGER no_stamp BEFORE INSERT ON meta BEGIN "
                     "SELECT RAISE(ABORT, 'read-only'); END")
        conn.commit()
    calls.clear()
    answers[top("b")] = http_error(429)
    got = ask(cfg, "P:a", "P:b", "P:c")
    check(got == {"P:a": priced(5), "P:b": PAUSED, "P:c": PAUSED}
          and paths() == [top("b")],
          f"{label}: {got}, asked {paths()}")
    calls.clear()
    seen.clear()
    got = ask(cfg, "P:a", "P:b", "P:c", value=seen.append)
    check(got == {"P:a": priced(5), "P:b": PAUSED, "P:c": PAUSED} and not calls
          and seen[0].prices["P:a"] == priced(5),
          f"{label}: the next lookup gave {got}, asked {paths()}")
    if writable:
        stamped(conn, market.REFUSED_STAMP, market.PAUSE_HOURS + 1)
    market._refused_at -= (market.PAUSE_HOURS + 1) * 3600
    answers[top("b")] = orders(6)
    got = ask(cfg, "P:a", "P:b", "P:c")
    check(got == {"P:a": priced(5), "P:b": priced(6), "P:c": priced(5)},
          f"{label}: after the pause {got}")
    conn.close()

# A refused item list is a refusal, not a failed list: still paused, not
# "unreachable", for the next lookup.
fresh_start()
cfg, conn = shelf(items=(("P:one", "warframe"),))
answers["/items"] = http_error(403)
got = [ask(cfg, "P:one"), ask(cfg, "P:one")]
check(got == [{"P:one": PAUSED}] * 2 and paths() == ["/items"],
      f"a refused item list: {got}, asked {paths()}")
conn.close()

# --- no usable answer: one request, unless it was about that listing alone --
for label, answer in (("network", urllib.error.URLError("down")),
                      ("timeout", TimeoutError("slow")),
                      ("cut off", http.client.IncompleteRead(b"{")),
                      ("500", http_error(500)),
                      ("no JSON", b"<html>"),
                      ("an error in the answer", {"error": "nope"}),
                      ("another shape", {"data": ["x"]})):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
    answers[top("a")] = answer
    said = []
    got = ask(cfg, "P:a", "P:b", report=said.append)
    check(got == {"P:a": UNREACHABLE, "P:b": UNREACHABLE}
          and paths() == [top("a")] and len(said) == 1,
          f"{label}: {got}, asked {paths()}, said {said}")
    conn.close()
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
answers[top("a")] = http_error(404)
answers[top("b")] = orders(8)
got = ask(cfg, "P:a", "P:b")
check(got == {"P:a": UNREACHABLE, "P:b": priced(8)}
      and paths() == [top("a"), top("b"), stats("b")],
      f"404: {got}, asked {paths()}")
# The same rewards on the next screen: the listing is left alone for the pause.
calls.clear()
check(ask(cfg, "P:a", "P:b") == got and not calls,
      f"404, the next lookup: asked {paths()}")
answers[top("a")] = orders(3)
RP._turned_down["a"] -= (market.PAUSE_HOURS + 1) * 3600
check(ask(cfg, "P:a", "P:b") == {"P:a": priced(3), "P:b": priced(8)}
      and paths() == [top("a"), stats("a")],
      f"404, after the pause: asked {paths()}")
conn.close()
for code in (401, 404, 410):
    fresh_start()
    cfg, conn = shelf(*((f"P:{slug}", slug) for slug in "abcd"))
    for slug in "abcd":
        answers[top(slug)] = http_error(code)
    for _press in range(5):
        ask(cfg, *(f"P:{slug}" for slug in "abcd"))
    want = 1 if code == 401 else 4              # a login asked for is a refusal
    check(len(calls) == want, f"{code} on 4 cards: {len(calls)} requests in 5 presses")
    conn.close()

# --- the four settings reach the lookup -------------------------------------
fresh_start()
cfg, conn = shelf(("P:a", "a"), items=(("P:a", "warframe"), ("P:new", "warframe")),
                  list_age=10)
answers[top("a")] = orders(1)
answers[top("new")] = orders(2)
answers["/items"] = {"data": [{"gameRef": "P:a", "slug": "a"},
                              {"gameRef": "P:new", "slug": "new"}]}
market.fetch_price(conn, "a")
aged(conn, "a", 100)
calls.clear()
check(ask(cfg, "P:a", "P:new") == {"P:a": priced(1), "P:new": UNTRADED}
      and paths() == [stats("a")],          # no price: only the sales figure
      f"with the defaults: asked {paths()}")
calls.clear()
stamped(conn, market.REFUSED_STAMP, 3)
for key, value in (("market_price_max_age_hours", 72), ("market_pause_hours", 2),
                   ("market_catalogue_max_age_hours", 5),
                   ("market_reward_timeout_seconds", 3)):
    cfg.override(f"sources.{key}", value)
got = ask(cfg, "P:a", "P:new")
check(got == {"P:a": priced(1), "P:new": priced(2)}
      and [call[:2] for call in calls]
      == [(top("a"), 3), ("/items", 3), (top("new"), 3), (stats("new"), 3)],
      f"with other settings: {got}, asked {[call[:2] for call in calls]}")
conn.close()

# --- cancelled after the first answer: nothing more is asked or said --------
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
answers[top("a")] = orders(1)
answers[top("b")] = orders(2)
seen.clear()
ask(cfg, "P:a", "P:b", value=seen.append, cancel=lambda: bool(calls))
check(paths() == [top("a")] and len(seen) == 1
      and seen[0].prices == {"P:a": WAITING, "P:b": WAITING},
      f"cancelled: asked {paths()}, said {seen}")
check(ask(cfg, "P:a") == {"P:a": priced(1)}
      and paths() == [top("a"), stats("a")],
      "the answer of a cancelled lookup was not stored")
conn.close()

# --- a lookup that waited for another one -----------------------------------
def behind_another(cfg, uniques, first_answer, meanwhile=lambda: None, **hooks):
    """What `look_up` gives that had to wait while another one asked for P:a.

    `first_answer` is what the market says to the other; `meanwhile` runs while
    this one waits.
    """
    asked_now, go_on, waits = (threading.Event() for _ in range(3))

    def held():
        asked_now.set()
        go_on.wait(10)
        return first_answer

    answers[top("a")] = held
    results: list = []
    first = threading.Thread(target=lambda: ask(cfg, "P:a"))
    second = threading.Thread(target=lambda: results.append(ask(
        cfg, *uniques, value=lambda _a: waits.set(), **hooks)))
    first.start()
    asked_now.wait(10)
    second.start()
    waits.wait(10)
    time.sleep(0.05)                            # from the answer to the lock
    meanwhile()
    go_on.set()
    first.join(10)
    second.join(10)
    return results[0]


# The other one's answer is kept when this one's own request fails.
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
answers[top("b")] = urllib.error.URLError("down")
got = behind_another(cfg, ["P:a", "P:b"], orders(45))
# Whether the other one's sales figure was there when this one gave up is open.
check(got["P:a"] in (priced(45), priced(45, None)) and got["P:b"] == UNREACHABLE
      and [path for path in paths() if path != stats("a")]
      == [top("a"), top("b")] and paths().count(stats("a")) == 1,
      f"behind another lookup, then no answer: {got}, asked {paths()}")
conn.close()
# Cancelled while it waited: it asks nothing any more.
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
answers[top("b")] = orders(1)
gone = threading.Event()
behind_another(cfg, ["P:b"], orders(45), gone.set, cancel=gone.is_set)
check(paths() == [top("a"), stats("a")],
      f"cancelled while it waited: asked {paths()}")
conn.close()

# --- two lookups at once ask for one thing once -----------------------------
for label, uniques_, first_path, want in (
        ("a part", ["P:a"], top("a"), [top("a"), stats("a")]),
        ("the item list", ["P:new"], "/items",
         ["/items", top("new"), stats("new")])):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"), items=(("P:new", "warframe"),),
                      list_age=None)
    asked_now, go_on, second_waits = (threading.Event() for _ in range(3))
    real = {top("a"): orders(4), top("new"): orders(4),
            "/items": {"data": [{"gameRef": "P:new", "slug": "new"}]}}
    answers.update(real)

    def held_answer():
        asked_now.set()
        go_on.wait(10)
        return real[first_path]

    answers[first_path] = held_answer
    results: list = []
    first = threading.Thread(target=lambda: results.append(ask(cfg, *uniques_)))
    second = threading.Thread(target=lambda: results.append(
        ask(cfg, *uniques_, value=lambda _a: second_waits.set())))
    first.start()
    check(asked_now.wait(10), f"overlap, {label}: the first request never came")
    second.start()
    # It has seen the stored state, still without the answer, and goes for the
    # lock the first one holds until `go_on`.
    check(second_waits.wait(10), f"overlap, {label}: the second never started")
    time.sleep(0.05)
    during = len(calls)
    go_on.set()
    first.join(10)
    second.join(10)
    check(during == 1 and paths() == want
          and results == [{uniques_[0]: priced(4)}] * 2,
          f"overlap, {label}: {during} while the first ran, asked {paths()}, "
          f"got {results}")
    conn.close()

# --- how often a part is sold --------------------------------------------------
fresh_start()
conn = database()
listed(conn, "P:a", "a")
answers[top("a")] = orders(7)
market.fetch_price(conn, "a")
later = datetime.timedelta
for label, answer, asked_on, total in (
        ("thirty days of one", sales(*[1] * 40), TODAY, 30),
        ("days without a row count as none",
         sales(100, 5, 7, ago=(30, 29, 0)), TODAY, 12),
        ("the day of the request is not waited for",
         sales(3, 4, ago=(1, 0)), TODAY - later(days=1), 7),
        ("sold eleven and thirty-one days ago",
         sales(9, 4, ago=(20, 0)), TODAY + later(days=10), 4),
        ("last sold six weeks ago", sales(4, ago=(0,)), TODAY + later(days=42), 0),
        ("a clock that is a year behind", sales(4, 2, ago=(30, 0)),
         TODAY - later(days=365), 2),
        ("never sold", sales(), TODAY, 0)):
    answers[stats("a")] = answer
    market.today = lambda day=asked_on: day
    got = market.fetch_sold(conn, "a")
    market.today = lambda: TODAY
    check(got == total == market.cached_sold(conn, "a"),
          f"{label}: {got}, stored {market.cached_sold(conn, 'a')}, not {total}")
conn.execute("UPDATE market_prices SET sold_at = datetime('now', '-200 hours')")
conn.commit()
check(market.cached_sold(conn, "a") is None
      and market.cached_sold(conn, "a", 201) is not None,
      "a sales figure older than a price may be is current")
# An older release writes the price again and leaves the figure as it was.
market.fetch_sold(conn, "a")
conn.execute("INSERT INTO market_prices(slug, sell_min) VALUES('a', 9) "
             "ON CONFLICT(slug) DO UPDATE SET sell_min=excluded.sell_min")
market.fetch_price(conn, "a")
check(market.cached_sold(conn, "a") == 0, "a new price took the sales figure away")
conn.close()

# A database from before the columns gets them, and keeps its rows.
older = home / "before-sales.sqlite"
old = sqlite3.connect(older)
old.executescript("""
    CREATE TABLE market_prices (
        slug TEXT PRIMARY KEY, sell_min INTEGER, buy_max INTEGER,
        sell_count INTEGER, fetched_at TEXT NOT NULL DEFAULT (datetime('now')),
        sell_median INTEGER, sell_median_at TEXT);
    INSERT INTO market_prices(slug, sell_min) VALUES('old_part', 12);
""")
old.close()
conn = dbq.connect(older)
row = market.stored_price(conn, "old_part")
check({"sold_30d", "sold_at"} <= set(row.keys()) and row["sell_min"] == 12
      and row["sold_30d"] is None and market.cached_sold(conn, "old_part") is None,
      f"an old database and the sales columns: {dict(row)}")
conn.close()

# The words, at their limits: 37 a day and up, under 9 a day.
check([RP.pace(total, 37, 9) for total in (1110, 1109, 270, 269, 0)]
      == [RP.OFTEN, None, None, RP.RARELY, RP.RARELY],
      "often and rarely do not start where they are set")
for total, words in ((1110, "  ·  often sold"), (1109, ""), (270, ""),
                     (269, "  ·  rarely sold")):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"))
    answers[top("a")] = orders(7)
    answers[stats("a")] = sales(total)
    part = S.Reward(position=1, raw_text="x", part_unique="P:a", name="x",
                    item_name="I")
    got = ask(cfg, "P:a")
    check(RP.line(part, got) == f"platinum: 7{words}" and got["P:a"].sold == total
          and RP.reserve(part, got) == "platinum: waiting",
          f"{total} sales: {RP.line(part, got)!r}, {got}")
    # The figure is stored, shown before any request, and not asked again.
    calls.clear()
    check(RP.initial(S.Verdict([part], None, None, ""), cfg) == got
          and ask(cfg, "P:a") == got and not calls,
          f"a current sales figure was asked again: {paths()}")
    cfg.override("sources.market_trade_counts", False)
    check(RP.line(part, ask(cfg, "P:a")) == "platinum: 7" and not calls,
          "switched off, and a word about the sales all the same")
    conn.close()

# No word without a number: nobody sells it, so nothing is asked about its sales.
fresh_start()
cfg, conn = shelf(("P:a", "a"))
answers[top("a")] = orders()
ask(cfg, "P:a")
check(paths() == [top("a")], f"a part without a seller: asked {paths()}")
conn.close()

# Every price before the first sales figure.
fresh_start()
cfg, conn = shelf(*((f"P:{slug}", slug) for slug in "abcd"))
for slug in "abcd":
    answers[top(slug)] = orders(5)
    answers[stats(slug)] = sales(2000)
seen.clear()
got = ask(cfg, *(f"P:{slug}" for slug in "abcd"), value=seen.append)
check(paths() == [top(s) for s in "abcd"] + [stats(s) for s in "abcd"]
      and all(price == priced(5, 2000, RP.OFTEN) for price in got.values()),
      f"the order with sales figures: {paths()}, {got}")
check([sum(p.sold is not None for p in answer.prices.values())
       for answer in seen] == [0, 0, 0, 0, 0, 1, 2, 3, 4],
      f"the words did not come one by one: {seen}")
# The same prices rank the same, with and without the words.
def ranking(prices):
    rewards = [reward(i + 1, f"P:{slug}") for i, slug in enumerate("abcd")]
    ranked = RP.ranked_with(S.rank(rewards), prices)
    return [(r.position, r.platinum) for r in ranked.rewards]


check(ranking(got) == ranking({u: priced(5, None) for u in got}),
      f"the sales figures changed the ranking: {ranking(got)}")
conn.close()

# Switched off: no request. Only a real true counts.
for value in (False, "false", "true", 1, 0, None):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"))
    cfg.override("sources.market_trade_counts", value)
    answers[top("a")] = orders(5)
    got = ask(cfg, "P:a")
    check(paths() == [top("a")] and got == {"P:a": priced(5, None)},
          f"market_trade_counts = {value!r}: asked {paths()}, {got}")
    conn.close()
cfg = config_mod.load()
check(cfg.get("sources.market_trade_counts") is True and RP.counts(cfg),
      "the sales figures are not on by default")
check((cfg.get("sources.market_often_sold_per_day"),
       cfg.get("sources.market_rarely_sold_per_day"))
      == (market.OFTEN_SOLD_PER_DAY, market.RARELY_SOLD_PER_DAY)
      == market.sold_thresholds(cfg) == market.sold_thresholds(None),
      f"the limits of the words: {market.sold_thresholds(cfg)}")
for often, rarely, want in (
        (50, 5, (50, 5)), (37.5, 0, (37.5, 0)), (-1, 5, (37, 5)),
        (50, -1, (50, 9)), ("50", True, (37, 9)), (math.inf, math.nan, (37, 9)),
        (9, 9, (37, 9)), (5, 20, (37, 9)), (5, None, (37, 9))):
    cfg.override("sources.market_often_sold_per_day", often)
    cfg.override("sources.market_rarely_sold_per_day", rarely)
    check(market.sold_thresholds(cfg) == want,
          f"limits {often!r} and {rarely!r}: {market.sold_thresholds(cfg)}")

# A statistics address that is gone, or an answer of no use, costs no price and
# is not asked again for the pause.
for label, answer in (("404", http_error(404)), ("410", http_error(410)),
                      ("no JSON", b"<html>"), ("a list", [1]),
                      ("another shape", {"payload": {}}),
                      ("no number", sales("many")),
                      ("no date", {"payload": {"statistics_closed": {"90days": [
                          {"datetime": "soon", "volume": 1}]}}})):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
    answers[top("a")] = orders(5)
    answers[top("b")] = orders(6)
    answers[stats("a")] = answers[stats("b")] = answer
    said = []
    got = ask(cfg, "P:a", "P:b", report=said.append)
    check(got == {"P:a": priced(5, None), "P:b": priced(6, None)}
          and paths() == [top("a"), top("b"), stats("a")] and len(said) == 1,
          f"statistics, {label}: {got}, asked {paths()}, said {said}")
    calls.clear()
    check(ask(cfg, "P:a", "P:b") == got and not calls and not market.paused(conn),
          f"statistics, {label}: the next lookup asked {paths()}")
    stamped(conn, market.STATISTICS_FAILED_STAMP, market.PAUSE_HOURS + 1)
    answers[stats("a")] = answers[stats("b")] = sales(1)
    got = ask(cfg, "P:a", "P:b")
    check(paths() == [stats("a"), stats("b")] and got["P:b"].pace == RP.RARELY,
          f"statistics, {label}: after the pause {paths()}, {got}")
    conn.close()

# No answer, or a fault of the server: the lookup ends, nothing is remembered.
for label, answer in (("network", urllib.error.URLError("down")),
                      ("500", http_error(500))):
    fresh_start()
    cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
    answers[top("a")] = orders(5)
    answers[top("b")] = orders(6)
    answers[stats("a")] = answer
    got = ask(cfg, "P:a", "P:b")
    check(got == {"P:a": priced(5, None), "P:b": priced(6, None)}
          and paths() == [top("a"), top("b"), stats("a")]
          and not market.statistics_failed(conn),
          f"statistics, {label}: {got}, asked {paths()}")
    conn.close()

# A refusal there pauses everything, and takes no price with it.
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"), ("P:c", "c"))
answers[top("a")] = orders(5)
answers[top("b")] = orders(6)
answers[stats("a")] = http_error(429)
got = ask(cfg, "P:a", "P:b")
check(got == {"P:a": priced(5, None), "P:b": priced(6, None)}
      and paths() == [top("a"), top("b"), stats("a")] and market.paused(conn),
      f"statistics refused: {got}, asked {paths()}")
calls.clear()
said = []
check(ask(cfg, "P:a", "P:b", report=said.append) == got and not calls and not said,
      f"after a refusal of the statistics: asked {paths()}, said {said}")
check(ask(cfg, "P:c") == {"P:c": PAUSED} and not calls,
      f"a new part after that refusal: asked {paths()}")
conn.close()

# --- the words, and which rewards get any -----------------------------------
part = reward(1, "P:a")
for price, words in ((WAITING, "waiting"), (priced(45), "45"),
                     (RP.RewardPrice(RP.NO_SELLER), "no seller"),
                     (UNTRADED, "not tradable"),
                     (UNREACHABLE, "market unreachable"),
                     (PAUSED, "lookups paused")):
    check(RP.line(part, {"P:a": price}) == f"platinum: {words}",
          f"{price}: {RP.line(part, {'P:a': price})!r}")
forma = (reward(2, None, "Forma Blueprint"),
         reward(3, "P:forma", "Forma Blueprint", "Forma"))
unread = reward(4, None, "???")
check(RP.line(part, {}) == "platinum: waiting"
      and [RP.line(f, {}) for f in forma] == ["platinum: not tradable"] * 2
      and RP.line(unread, {}) is None,
      "a missing price, Forma or an unread card got the wrong words")
check([RP.line(r, None) for r in (part, *forma, unread)] == [None] * 4,
      "a line although prices are off")
# The width the overlay keeps: the first line's, on every card with a line.
check([RP.reserve(r, {"P:a": priced(45)}) for r in (part, *forma, unread)]
      == ["platinum: waiting"] * 3 + [None]
      and RP.reserve(part, {}) == RP.line(part, {})
      and RP.reserve(part, None) is None,
      f"the reserve: {[RP.reserve(r, {}) for r in (part, *forma, unread)]}")
verdict = S.Verdict([part, *forma, unread], None, None, "")
cfg = config_mod.load()
check(RP.initial(verdict, cfg) == {"P:a": WAITING} and RP.initial(None, cfg) is None,
      f"before the first answer: {RP.initial(verdict, cfg)}")

# -- one value for the card and the ranking, and the stored prices at once
for state in (WAITING, RP.RewardPrice(RP.NO_SELLER), RP.RewardPrice(RP.UNTRADED),
              RP.RewardPrice(RP.UNREACHABLE), RP.RewardPrice(RP.PAUSED)):
    check(RP.platinum_of(part, {"P:a": state}) is None,
          f"{state.state} counts as a price")
check(RP.platinum_of(part, {"P:a": RP.RewardPrice(RP.PRICED, 45)}) == 45
      and RP.platinum_of(part, None) is None and RP.platinum_of(part, {}) is None
      and all(RP.platinum_of(card, {"P:a": RP.RewardPrice(RP.PRICED, 45)}) is None
              for card in (*forma, unread)),
      "the value the ranking reads is not the number of the line")
cfg.override("sources.market_reward_prices", False)
check(RP.initial(verdict, cfg) is None, "switched off, and prices all the same")

# --- the buttons of the Ducats and Trading pages ----------------------------
from PySide6.QtCore import QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget  # noqa: E402

from ui.widgets.market_lookup import MarketLookup  # noqa: E402
from ui.workers import reward_lookup  # noqa: E402

app = QApplication([])


class Page(MarketLookup, QWidget):
    """The least a page needs to offer the two buttons over these rows."""

    def __init__(self, cfg, conn, *uniques):
        super().__init__()
        self.cfg, self.conn, self.uniques = cfg, conn, list(uniques)
        self.init_market_lookup()
        self.rows = QVBoxLayout(self)
        self.refresh()

    def refresh(self):
        self._market_widgets = {}
        while self.rows.count():
            self.rows.takeAt(0).widget().deleteLater()
        self.rows.addWidget(self._market_row(self.uniques, "list"))

    @property
    def row(self):
        return self._market_widgets["list"]


def wait_until(condition, seconds: float = 5.0) -> bool:
    end = time.monotonic() + seconds
    while not condition() and time.monotonic() < end:
        app.processEvents()
        time.sleep(0.01)
    return bool(condition())


def shop(*slugs, list_age: float | None = 1):
    """A page over parts named after their slugs, all known, each worth 5."""
    fresh_start()
    cfg, conn = shelf(*((f"P:{slug}", slug) for slug in slugs),
                      items=[(f"P:{slug}", "warframe") for slug in slugs],
                      list_age=list_age)
    for slug in slugs:
        answers[top(slug)] = orders(5)
    return cfg, conn, Page(cfg, conn, *(f"P:{slug}" for slug in slugs))


def then(action, answer, after_ms: int = 0):
    """An answer; `action` is an event that comes in while it is on its way."""
    def given():
        QTimer.singleShot(after_ms, action)
        return answer
    return given


# Stop, as a click arrives: an event, delivered when the loop looks for one.
for which in ("button", "again"):
    for label, after_ms, interval in (("while the request runs", 0, 0.0),
                                      ("while it waits for its turn", 50, 0.3)):
        cfg, conn, page = shop("a", "b", "c", "d")
        market.MIN_INTERVAL = interval
        answers[top("a")] = then(lambda: getattr(page.row, which).click(),
                                 orders(5), after_ms)
        getattr(page.row, which).click()
        market.MIN_INTERVAL = 0.0
        check(paths() == [top("a")], f"Stop {label} ({which}): asked {paths()}")
        # The rebuilt button stands where Stop was: a second click is no start.
        new = getattr(page.row, which)
        check(not new.isEnabled() and new.text().endswith("(3)"),
              f"right after Stop the new button is on: {new.text()!r}")
        new.click()
        check(len(calls) == 1 and wait_until(new.isEnabled),
              f"a second click on Stop asked {paths()}, or the button stays off")
        conn.close()
cfg, conn, page = shop("a", "b", list_age=None)
page.uniques.append("P:new")
answers["/items"] = {"data": [{"gameRef": "P:a", "slug": "a"}]}
page.refresh()
QTimer.singleShot(0, lambda: page.row.button.click())
page.row.button.click()
check(not calls, f"Stop before the item list: asked {paths()}")
conn.close()

# Closing the window ends the lookup like Stop.
from ui.main_window import MainWindow  # noqa: E402

cfg, conn, page = shop("a", "b", "c")
window = MainWindow(cfg)
window.remember_geometry = False
window.register_page("Ducats", page)
window.show()
answers[top("a")] = then(window.close, orders(5))
page.row.button.click()
check(paths() == [top("a")] and not window.isVisible(),
      f"after the window was closed: asked {paths()}")
conn.close()

# A refusal ends a running lookup, whoever got it; an older one does not stop
# "Look up platinum prices" from starting.
cfg, conn, page = shop("a", "b", "c")
market._refused_at = market.clock() - 60
page.refresh()
check(page.row.button.isEnabled() and not page.row.again.isEnabled(),
      "during the pause the wrong button is off")
answers[top("other")] = http_error(429)


def refused_elsewhere():
    def ask_there():
        there = dbq.connect(cfg.db_path)
        with contextlib.suppress(market.MarketRefused):
            market.fetch_price(there, "other")
        there.close()

    thread = threading.Thread(target=ask_there)
    thread.start()
    thread.join(10)
    return orders(5)


answers[top("a")] = refused_elsewhere
page.row.button.click()
check(paths() == [top("a"), top("other")]
      and page.row.note.text()
      == "Stopped: warframe.market refused a request in the meantime.",
      f"refused elsewhere: asked {paths()}, the note says {page.row.note.text()!r}")
conn.close()

# What a refusal of its own says: no "try again in a minute" beside the pause.
cfg, conn, page = shop("a", "b")
cfg.override("sources.market_pause_hours", 5)
answers[top("a")] = http_error(429)
page.row.button.click()
check(page.row.note.text() == "warframe.market is rate-limiting this connection "
      "(429). No refresh for 5 hours." and paths() == [top("a")],
      f"after a 429 the note says {page.row.note.text()!r}, asked {paths()}")
check(not page.row.again.isEnabled()
      and page.row.again.toolTip().endswith("less than 5 hours ago."),
      f"after a 429: {page.row.again.toolTip()!r}")
conn.close()

# Any other error: the buttons come back, and no lock stays on the database.
for label, path, answer in (
        ("a list row without a slug", "/items",
         {"data": [{"gameRef": "P:a", "slug": "a"}, {"gameRef": "P:b"}]}),
        ("an answer cut off", top("a"), http.client.IncompleteRead(b"{")),
        ("another shape", top("a"), {"data": ["x"]})):
    cfg, conn, page = shop("a", "b", list_age=None if path == "/items" else 1)
    if path == "/items":
        page.uniques.append("P:new")
        page.refresh()
    answers[path] = answer
    with contextlib.redirect_stderr(io.StringIO()):
        page.row.button.click()
    check(paths() == [path] and not conn.in_transaction
          and page.row.button.text().startswith("Look up platinum prices")
          and page.row.note.text() and wait_until(page.row.button.isEnabled),
          f"{label}: asked {paths()}, transaction {conn.in_transaction}, "
          f"button {page.row.button.text()!r}, note {page.row.note.text()!r}")
    conn.close()
# A price that cannot be stored leaves no transaction open either.
cfg, conn, page = shop("a")
conn.execute("CREATE TRIGGER no_price BEFORE INSERT ON market_prices BEGIN "
             "SELECT RAISE(ABORT, 'no'); END")
conn.commit()
try:
    market.fetch_price(conn, "a")
    check(False, "a price that was not stored raised nothing")
except sqlite3.Error:
    check(not conn.in_transaction, "a price that was not stored left a transaction")
conn.close()


# --- the note and the tooltips: every price of the rows, and why it is asked --
def without_median(conn, slug: str, hours: float) -> None:
    """A price as release 1.5.2 stores it."""
    conn.execute("INSERT OR REPLACE INTO market_prices(slug, sell_min, fetched_at) "
                 "VALUES(?, 5, datetime('now', ?))", (slug, f"-{hours} hours"))
    conn.commit()


from wft import trading  # noqa: E402

cfg, conn, page = shop("a", "b", "c", "d")
check(page.row.note.text() == "warframe.market has not been asked yet.",
      f"without a price the note says {page.row.note.text()!r}")
market.fetch_price(conn, "a")
aged(conn, "a", 60 * 24)
page.refresh()
check(page.row.note.text() == "No price here is newer than 7 days.",
      f"with an old price the note says {page.row.note.text()!r}")
OLDER = "stored by an older version of the tracker; a lookup asks for them again."
without_median(conn, "b", 24)
without_median(conn, "c", 1 / 6)
page.refresh()
check(page.row.note.text()
      == f"1 price(s) here are older than 7 days. 2 price(s) here were {OLDER}",
      f"with prices of 1.5.2 the note says {page.row.note.text()!r}")
check("in the last 7 days are not asked again, except 2 that an older version of "
      "the tracker stored." in page.row.button.toolTip()
      and "less than 1 hour ago is left alone, except 1 that an older version of "
      "the tracker stored." in page.row.again.toolTip(),
      f"with prices of 1.5.2: {page.row.button.toolTip()!r}, "
      f"{page.row.again.toolTip()!r}")
market.fetch_price(conn, "d")
page.refresh()
today = trading.date_span([market.stored_price(conn, "d")["fetched_at"]])
check(page.row.note.text() == f"Prices from warframe.market, checked {today}. "
      f"1 price(s) here are older than 7 days. 2 price(s) here were {OLDER}",
      f"with a current price beside them the note says {page.row.note.text()!r}")
for slug in "abc":
    market.fetch_price(conn, slug)
page.refresh()
check(page.row.note.text() == f"Prices from warframe.market, checked {today}."
      and "except" not in page.row.button.toolTip() + page.row.again.toolTip(),
      f"all current: {page.row.note.text()!r}, {page.row.again.toolTip()!r}")

# The configured age of a price, on the pages themselves.
from ui.views.ducat_view import DucatView  # noqa: E402
from ui.views.trading_view import TradingView  # noqa: E402

for slug in "abcd":
    aged(conn, slug, 100)
for hours, count, words in ((168, 0, "7 days"), (72, 4, "3 days")):
    cfg.override("sources.market_price_max_age_hours", hours)
    for real in (DucatView(cfg), TradingView(cfg, "offer")):
        name = f"{type(real).__name__} at {hours} hours"
        holder = real._market_row(page.uniques, "probe")
        row = real._market_widgets["probe"]
        check(row.button.text() == (f"Look up platinum prices ({count})" if count
                                    else "Platinum prices are current"),
              f"{name}: the button says {row.button.text()!r}")
        check(f"current for {words}" in row.again.toolTip()
              and (not count or f"in the last {words} " in row.button.toolTip()),
              f"{name}: {row.button.toolTip()!r}, {row.again.toolTip()!r}")
        check((row.note.text() == f"No price here is newer than {words}.") == bool(count),
              f"{name}: the note says {row.note.text()!r}")
        if isinstance(real, DucatView):
            cell = real._platinum_cell("P:a").text()
            check((cell == "—") == bool(count), f"{name}: the cell says {cell!r}")
        real.conn.close()
conn.close()

# --- the reward screen's worker: cancelled, waited for ----------------------
fresh_start()
cfg, conn = shelf(("P:a", "a"), ("P:b", "b"))
asked_now, go_on = threading.Event(), threading.Event()


def held_a():
    asked_now.set()
    go_on.wait(10)
    return orders(1)


answers[top("a")] = held_a
answers[top("b")] = orders(2)
worker = reward_lookup.start(cfg, 1, ["P:a", "P:b"], lambda _answer: None,
                             lambda _message: None)
check(asked_now.wait(10), "the worker asked nothing")
worker.cancel()
check(worker.isRunning(), "the worker did not wait for its answer")
threading.Timer(0.2, go_on.set).start()
check(reward_lookup.wait_for_lookups(cfg) is True and not worker.isRunning(),
      "waiting for the lookups ended before the worker did")
check(paths() == [top("a")], f"a cancelled worker asked {paths()}")
check(wait_until(lambda: not reward_lookup._in_flight), "the ended worker is kept")
conn.close()

# --- leaving the program while a lookup or a page's request runs ---------------
#: `main` itself, with stand-ins for the window and what starts beside it. What
#: argv[3] names - a price lookup, or the request of the Fissures page - sleeps
#: for argv[1] seconds, the program is left as it starts. The board's request
#: gets its wait at `aboutToQuit`, as `build_application` gives it, only shorter.
LEAVING = """
import sys, time
from types import SimpleNamespace
sys.path.insert(0, sys.argv[2])
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
from ui import app as app_mod
from ui.views import whatsnew_dialog
from ui.workers import reward_lookup

seconds = float(sys.argv[1])
reward_lookup.look_up = lambda cfg, press, uniques: time.sleep(seconds)
wait = reward_lookup.wait_for_lookups
def waiting(cfg):
    print("wait", flush=True)
    return wait(cfg)
reward_lookup.wait_for_lookups = waiting

def build(cfg, page):
    app = QApplication([])
    def show():
        if sys.argv[3] == "lookup":
            reward_lookup.start(cfg, 1, ["P:a"], lambda a: None, lambda m: None)
        app.aboutToQuit.connect(lambda: print("overlay off", flush=True))
        if sys.argv[3] == "board":
            from ui.views import fissure_view
            from ui.workers.task import TaskWorker
            worker = TaskWorker(lambda: time.sleep(seconds))
            fissure_view._in_flight.add(worker)
            worker.finished.connect(lambda w=worker: fissure_view._in_flight.discard(w))
            worker.start()
            app.aboutToQuit.connect(lambda: fissure_view.wait_for_fetches(3000))
        QTimer.singleShot(0, lambda: app.exit(3))
    return app, SimpleNamespace(relic_panel=None, show=show)

app_mod.build_application = build
app_mod._tidy_kept_pictures = lambda cfg: None
app_mod.build_scheduler = lambda *a: SimpleNamespace(start=lambda: None)
whatsnew_dialog.is_fresh_install = lambda cfg: False
whatsnew_dialog.start = lambda *a: None
sys.exit(app_mod.main([]))
"""
away = pathlib.Path(tempfile.mkdtemp(prefix="wft-leaving-"))
(away / "warframe-tracker").mkdir()
(away / "warframe-tracker" / "config.toml").write_text(
    "[sources]\nmarket_reward_timeout_seconds = 0.2\n")
# A request still open when Python tears down aborts the process (exit code -6).
# For the lookup `leave` has always waited and then left without the teardown;
# for the board it did not until 1.7.1, and a board slow to answer ended the
# program - and the self-test of a release build - in that abort.
for what, seconds, stuck in (("lookup", 0.3, False), ("lookup", 60, True),
                             ("board", 0.3, False), ("board", 60, True)):
    done = subprocess.run(
        [sys.executable, "-c", LEAVING, str(seconds),
         str(pathlib.Path(__file__).resolve().parent.parent), what],
        env=dict(os.environ, HOME=str(away), XDG_CONFIG_HOME=str(away),
                 XDG_DATA_HOME=str(away)),
        capture_output=True, text=True, timeout=50)
    check(done.returncode == 3 and done.stdout.split("\n")[:2] == ["overlay off", "wait"]
          and ("did not end in time" in done.stderr) == stuck,
          f"leaving during a {what} of {seconds} s: exit code {done.returncode}, "
          f"said {done.stdout!r}, {done.stderr[-600:]!r}")

# -- which card is ahead in which line ----------------------------------
from ui.widgets.reward_card import details_for, line_leaders  # noqa: E402


def cards(*facts):
    """Ranked rewards from dicts, each a recognised part unless it says not."""
    return S.rank([S.Reward(position=i + 1, **{
        "raw_text": f"Part {i}", "part_unique": f"P:{i}", "name": f"Part {i}",
        "item_name": "Item", "active_relics": 1, **fact})
        for i, fact in enumerate(facts)]).rewards


def ahead(rewards, *platinum):
    """Per card what it leads; a number is a price, a string a state."""
    prices = {r.part_unique: (RP.RewardPrice(RP.PRICED, p) if isinstance(p, int)
                              else RP.RewardPrice(p))
              for r, p in zip(rewards, platinum) if p is not None}
    leads = line_leaders(rewards, prices)
    return [set(leads[r.position]) for r in rewards]


def of(kind, leads):
    return [i for i, kinds in enumerate(leads) if kind in kinds]


three = cards({"ducats": 45, "own_chance": 0.3}, {"ducats": 100, "own_chance": 0.1},
              {"ducats": 15, "own_chance": 0.2})
got = ahead(three, 10, 3, 5)
check((of("platinum", got), of("ducats", got), of("chance", got)) == ([0], [1], [1]),
      f"best line: the three comparisons give {got}")
got = ahead(cards({"ducats": 45, "own_chance": 0.1}, {"ducats": 45, "own_chance": 0.1}),
            7, 7)
check(got == [set(), set()], f"best line: all equal marked {got}")
got = ahead(three, 10, 10, 5)
check(of("platinum", got) == [0, 1], f"best line: two sharing the best give {got}")
for other in (RP.UNTRADED, RP.NO_SELLER, RP.WAITING, RP.UNREACHABLE, RP.PAUSED, None):
    got = ahead(three, 10, other, other)
    check(of("platinum", got) == [], f"best line: one price beside {other!r} gives {got}")
got = ahead(three, 10, RP.UNTRADED, 5)
check(of("platinum", got) == [0], f"best line: an untradable card gives {got}")
# The rarest card has no line about the relics: nobody is marked.
got = ahead(cards({"own_chance": 0.0, "active_relics": 0}, {"own_chance": 0.1},
                  {"own_chance": 0.3}))
check(of("chance", got) == [], f"best line: the rarest without a line gives {got}")
got = ahead(cards({"own_chance": 0.0}, {"own_chance": 0.3}))
check(of("chance", got) == [0], f"best line: rare with only relics left gives {got}")
# Compared as shown: two cards that both read "~30%" are level, and of two
# that only say how many relics still drop them, the fewer is the rarer.
got = ahead(cards({"own_chance": 0.304}, {"own_chance": 0.298}, {"own_chance": 0.5}))
check(of("chance", got) == [0, 1], f"best line: 30.4% and 29.8% give {got}")
got = ahead(cards({"own_chance": 0.304}, {"own_chance": 0.298}))
check(of("chance", got) == [], f"best line: two cards reading ~30% give {got}")
got = ahead(cards({"own_chance": 0.0, "active_relics": 2},
                  {"own_chance": 0.02, "active_relics": 1}, {"own_chance": 0.3}))
check(of("chance", got) == [1], f"best line: 2 relics beside 1 relic gives {got}")
# Forma and an unreadable card never lead and are not counted.
mixed = cards({"ducats": 45, "own_chance": 0.3},
              {"item_name": "Forma Blueprint", "name": "Forma Blueprint",
               "ducats": 100, "own_chance": 0.0},
              {"part_unique": None, "name": "", "ducats": 100, "own_chance": 0.0})
got = ahead(mixed, 10, 99, None)
check(got == [set(), set(), set()], f"best line: Forma or an unread card counted: {got}")
# Not mastered yet beside an already mastered one; a wanted part beside one
# that is not. Level on all cards, or Forma on the other side: nobody.
have = {"owned_count": 1, "item_mastered": True}
got = ahead(cards(have, {**have, "item_mastered": False}, {**have, "item_mastered": False},
                  {**have, "owned_count": 0}))
check(of("mastery", got) == [1, 2] and of("missing", got) == [3],
      f"best line: mastery and missing give {got}")
got = ahead(cards(have, have))
check(got == [set(), set()], f"best line: two mastered parts held give {got}")
got = ahead(cards({"owned_count": 0}, {"owned_count": 0}))
check(got == [set(), set()], f"best line: two new missing parts give {got}")
got = ahead(cards({"owned_count": 0}, {"item_name": "Forma Blueprint",
                                       "name": "Forma Blueprint"}, {"part_unique": None}))
check(got == [set(), set(), set()],
      f"best line: a lone part beside Forma and an unread card gives {got}")
# On the page the mastery line already has the colour it would take.
fresh = cards(have, {**have, "item_mastered": False})
check(details_for(fresh[1]) == details_for(fresh[1], frozenset({"mastery", "missing"})),
      "best line: the two new comparisons changed a card of the page")

# The card's lines take the colour; the words stay.
plain = details_for(three[1])
marked = details_for(three[1], frozenset({"ducats", "chance"}))
check([text for text, _key in plain] == [text for text, _key in marked]
      and [key for _text, key in plain] == ["text", "good", "dim", "dim"]
      and [key for _text, key in marked] == ["text", "good", "best", "best"],
      f"best line: the card's lines are {plain} and {marked}")

# -- "vaulted": out of the drop tables, whatever the player holds --------
from ui.widgets.reward_card import is_vaulted, overlay_ahead, overlay_lines, vault_line  # noqa: E402

gone = {"reach": "scarce", "active_relics": 0, "owned_count": 2}
drops = {"reach": "farmable", "active_relics": 3, "owned_count": 1}
pair = cards(gone, drops, {"owned_count": 1})
check([is_vaulted(r) for r in pair] == [True, False, None],
      f"vaulted: known, known and unknown give {[is_vaulted(r) for r in pair]}")
check(vault_line(pair[0]) == ("vaulted", "dim") and vault_line(pair[1]) is None
      and vault_line(pair[2]) is None, "vaulted: the line stands on the wrong cards")
got = ahead(pair)
check(of("vaulted", got) == [0], f"vaulted: beside a part that still drops gives {got}")
got = ahead(cards(gone, gone))
check(of("vaulted", got) == [], f"vaulted: two vaulted parts give {got}")
# A card whose vault status is not known is no "still drops": nobody is marked.
got = ahead(cards(gone, {"owned_count": 1}))
check(of("vaulted", got) == [], f"vaulted: beside an unknown status gives {got}")
# The overlay: its own line, the last, so the other lines keep their height; an
# owned part gets it too, Forma and an unread card do not.
lines_of = overlay_lines(pair[0], {pair[0].part_unique: RP.RewardPrice(RP.PRICED, 7)})
check(lines_of[0].startswith("platinum") and lines_of[-1] == "vaulted"
      and lines_of.count("vaulted") == 1 and "OWNED" in lines_of[-2],
      f"vaulted: the overlay's lines are {lines_of}")
check("vaulted" not in overlay_lines(pair[1]), "vaulted: a part that drops got the line")
leads = line_leaders(pair, {})
check(overlay_ahead(pair[0], {}, leads[pair[0].position])
      == [len(overlay_lines(pair[0], {})) - 1],
      f"vaulted: the overlay marks {overlay_ahead(pair[0], {}, leads[pair[0].position])}")
forma = cards({**gone, "item_name": "Forma Blueprint", "name": "Forma Blueprint"})[0]
check("vaulted" not in overlay_lines(forma) and details_for(forma) == [],
      "vaulted: Forma got the line")
most = cards({**gone, "ducats": 45, "item_mastered": True, "set_owned": 3, "set_total": 4,
              "owned_count": 0, "reach": "unreachable"})[0]
check(len(overlay_lines(most, {most.part_unique: RP.RewardPrice(RP.PRICED, 7)})) == 5,
      "vaulted: the fullest card has not five lines: "
      f"{overlay_lines(most, {most.part_unique: RP.RewardPrice(RP.PRICED, 7)})}")
# The card of the page: with the line of how it can still be had, in four lines.
card = details_for(cards({**gone, "ducats": 45, "own_chance": 0.3})[0])
check(len(card) == 4 and card[-1] == ("vaulted  ·  your relics give ~30%", "dim"),
      f"vaulted: the card's lines are {card}")
card = details_for(cards({**gone, "ducats": 45})[0], frozenset({"vaulted"}))
check(card[-1] == ("vaulted", "best"), f"vaulted: marked, the card's lines are {card}")

if problems:
    print("FAILED")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("reward prices: age, median, refusals, throttle, timeout, the lookup "
      "and its words, the buttons, the worker, leaving OK")
