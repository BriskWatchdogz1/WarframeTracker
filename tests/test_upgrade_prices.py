#!/usr/bin/env python3
"""Prices of mods and arcanes (wft/market/upgrades).

What is read from a list of orders, what one request stores, what a failed one
leaves, what is due next, the three settings, and the rotation that asks by itself
(ui/workers/price_rotation) on a clock of the test. `client._get` is replaced for
the whole run: nothing here reaches a server.

Run: python3 tests/test_upgrade_prices.py
"""
from __future__ import annotations

import contextlib
import datetime
import math
import os
import pathlib
import sqlite3
import sys
import tempfile
import threading
import time
from typing import NamedTuple

import pin_language  # noqa: E402,F401  the interface in English
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp(prefix="wft-config-")
os.environ["XDG_DATA_HOME"] = tempfile.mkdtemp(prefix="wft-data-")
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from wft import config as config_mod  # noqa: E402
from wft.data import db as dbq  # noqa: E402
from wft.market import client as market  # noqa: E402
from wft.market import upgrades as U  # noqa: E402
from wft.upgrades import catalogue, holdings  # noqa: E402
from wft.upgrades import transfer as T  # noqa: E402

problems: list[str] = []


def check(ok, text):
    if not ok:
        problems.append(text)


home = pathlib.Path(tempfile.mkdtemp(prefix="wft-upgrade-prices-"))

#: Every request, as the path below the API.
calls: list[str] = []
#: What the market answers, by path: a payload or an exception to raise.
answers: dict = {}


def fake_get(path, timeout=None, base=market.BASE):
    calls.append(path)
    answer = answers[path]
    if callable(answer):
        answer = answer()
    if isinstance(answer, Exception):
        raise answer
    return answer


market._get = fake_get


def fresh_start() -> None:
    calls.clear()
    answers.clear()
    market._refused_at = None


def order(platinum, rank=None, kind="sell", status="ingame") -> dict:
    made = {"type": kind, "platinum": platinum, "user": {"status": status}}
    if rank is not None:
        made["rank"] = rank
    return made


def address(slug: str) -> str:
    return f"/orders/item/{slug}"


def thing(name: str, kind: str = "mod", max_rank: int = 10, special=None):
    return catalogue.Upgrade(f"/Lotus/Upgrades/{name}", name, kind, max_rank,
                             None, None, special)


_databases = 0


def database(*things) -> sqlite3.Connection:
    """A new database with these in the catalogue and on the market list."""
    global _databases
    _databases += 1
    conn = dbq.connect(home / f"prices-{_databases}.sqlite")
    catalogue.store(conn, list(things))
    U.keep_listed(conn, [{"gameRef": t.unique_name, "slug": t.name.lower()}
                         for t in things])
    conn.commit()
    return conn


def aged(conn, slug: str, days: float, column: str = "fetched_at") -> None:
    conn.execute(f"UPDATE upgrade_prices SET {column} = datetime('now', ?) "
                 "WHERE slug = ?", (f"-{days} days", slug))
    conn.commit()


def priced(conn, slug: str, days: float) -> None:
    conn.execute("INSERT INTO upgrade_prices(slug, rank0_count, max_count, "
                 "fetched_at) VALUES(?, 0, 0, datetime('now', ?))",
                 (slug, f"-{days} days"))
    conn.commit()


def whole(row) -> dict | None:
    return None if row is None else dict(row)


# --- read_offers -------------------------------------------------------------
mixed = [order(40, 0), order(30, 0), order(90, 10), order(120, 10),
         order(1, 0, kind="buy"), order(2, 10, kind="buy"),
         order(3, 0, status="online"), order(4, 10, status="offline"),
         order(5, 5), {"type": "sell", "platinum": 6}, order("7", 0), "junk"]
got = U.read_offers({"data": mixed}, 10)
check(got == (30, 2, 90, 2), f"mixed orders: {got}")
got = U.read_offers({"data": {"orders": mixed}}, 10)
check(got == (30, 2, 90, 2), f"orders one level down: {got}")
got = U.read_offers({"data": [order(8), order(9, 0)]}, 5)
check(got == (8, 2, None, 0), f"an order without a rank: {got}")
got = U.read_offers({"data": [order(8), order(9, 0)]}, 0)
check(got == (8, 2, None, 0), f"a thing without ranks: {got}")
got = U.read_offers({"data": []}, 10)
check(got == (None, 0, None, 0), f"an empty list: {got}")
for broken in ({}, {"data": None}, {"data": {}}):
    try:
        U.read_offers(broken, 10)
        check(False, f"no error for {broken}")
    except market.MarketError:
        pass

# --- keep_listed, through refresh_catalogue -----------------------------------
fresh_start()
conn = dbq.connect(home / "catalogue.sqlite")
conn.execute("INSERT INTO items(unique_name, name, category) "
             "VALUES('/Lotus/Prime', 'Thing Prime', 'warframe')")
vitality, arcane = thing("Vitality"), thing("Energize", "arcane", 5)
riven = thing("Riven", special="riven", max_rank=8)
catalogue.store(conn, [vitality, arcane, riven])
conn.commit()
answers["/items"] = {"data": [
    {"gameRef": "/Lotus/Prime", "slug": "thing_prime_set", "id": "1",
     "tags": ["set"]},
    {"gameRef": vitality.unique_name, "slug": "vitality", "maxRank": 10},
    {"gameRef": arcane.unique_name, "slug": "energize"},
    {"gameRef": riven.unique_name, "slug": "riven", "maxRank": 8},
]}
check(market.refresh_catalogue(conn) == 1, "the count is that of parts and items")
check([r["slug"] for r in conn.execute("SELECT slug FROM market_items")]
      == ["thing_prime_set"], "market_items holds more or less than the part")
rows = [tuple(r) for r in conn.execute(
    "SELECT slug, kind, max_rank FROM market_upgrades ORDER BY slug")]
check(rows == [("energize", "arcane", 5), ("vitality", "mod", 10)],
      f"market_upgrades: {rows}")
check(U.listed(conn, vitality.unique_name)["slug"] == "vitality"
      and U.listed(conn, riven.unique_name) is None, "listed")

# Nothing that matches parts stays an error, and stores no mod either.
conn.execute("DELETE FROM market_upgrades")
conn.commit()
answers["/items"] = {"data": answers["/items"]["data"][1:]}
try:
    market.refresh_catalogue(conn)
    check(False, "a list without any part was taken")
except market.MarketError:
    pass
check(conn.execute("SELECT COUNT(*) FROM market_upgrades").fetchone()[0] == 0,
      "a failed refresh kept its mods")
conn.close()

# --- what is listed of the specials, and due ---------------------------------
fresh_start()
specials = [thing(n, special=n.lower())
            for n in ("Conclave", "Requiem", "Operator", "Riven", "Flawed")]
conn = database(*specials)
check([r["slug"] for r in conn.execute(
    "SELECT slug FROM market_upgrades ORDER BY slug")]
      == ["conclave", "operator", "requiem"], "listed specials")
check(U.due_count(conn, 7) == 3 and U.next_due(conn, 7, 6).slug == "conclave",
      "a Conclave mod is not due")
answers[address("conclave")] = {"data": [order(12, 0)]}
check(U.fetch(conn, specials[0].unique_name)["rank0_min"] == 12
      and U.due_count(conn, 7) == 2, "the price of a Conclave mod")
conn.close()

# --- fetch -------------------------------------------------------------------
fresh_start()
conn = database(vitality)
name = vitality.unique_name
check(U.stored(conn, name) is None and U.is_old(None, 7), "nothing stored yet")
check(U.fetch(conn, "/Lotus/Unlisted") is None and not calls,
      "a thing off the list was asked for")
answers[address("vitality")] = {"data": [order(4, 0), order(38, 10)]}
row = U.fetch(conn, name)
check(calls == [address("vitality")], f"requests: {calls}")
check(tuple(row[k] for k in ("rank0_min", "rank0_count", "max_min", "max_count",
                             "origin", "state")) == (4, 1, 38, 1, "market", "ok"),
      f"stored: {whole(row)}")
check(row["fetched_at"] == row["tried_at"] and not U.is_old(row, 3),
      f"the time of the price: {whole(row)}")
check(conn.execute("SELECT COUNT(*) FROM upgrade_prices").fetchone()[0] == 1,
      "more than one row")

# Nobody selling is an answer.
aged(conn, "vitality", 8)
check(U.is_old(U.stored(conn, name), 7) and not U.is_old(U.stored(conn, name), 9),
      "is_old")
answers[address("vitality")] = {"data": []}
row = U.fetch(conn, name)
check((row["rank0_min"], row["rank0_count"], row["state"]) == (None, 0, "ok"),
      f"nobody sells: {whole(row)}")
check(U.next_due(conn, 7, 6) is None and U.due_count(conn, 7) == 0,
      "an answer without a seller is asked for again")

# A 404 keeps the old price and waits.
aged(conn, "vitality", 8)
before = whole(U.stored(conn, name))
answers[address("vitality")] = market.MarketError("x", 404)
check(U.fetch(conn, name) is None, "a 404 returned a row")
row = U.stored(conn, name)
check(row["state"] == "unlisted" and row["fetched_at"] == before["fetched_at"],
      f"after a 404: {whole(row)}")
check(U.next_due(conn, 7, 6) is None and U.due_count(conn, 7) == 1,
      "a 404 is due at once")
aged(conn, "vitality", 1, "tried_at")
check(U.next_due(conn, 7, 6) is not None, "a 404 is not due after the wait")

# Any other error is noted and passed on.
answers[address("vitality")] = market.MarketError("x", 500)
try:
    U.fetch(conn, name)
    check(False, "a 500 was swallowed")
except market.MarketError:
    pass
check(U.stored(conn, name)["state"] == "error" and U.next_due(conn, 7, 6) is None,
      "a 500 is not noted")

# A refusal and no connection leave the row alone.
before = whole(U.stored(conn, name))
for failure in (market.MarketUnreachable("x"), market.MarketRefused("x", 429)):
    market._refused_at = None
    answers[address("vitality")] = failure
    try:
        U.fetch(conn, name)
        check(False, f"{type(failure).__name__} was swallowed")
    except type(failure):
        pass
    check(whole(U.stored(conn, name)) == before,
          f"{type(failure).__name__} changed the row")
check(market.paused(conn), "a refusal starts no pause")
conn.close()

# --- the order of next_due ----------------------------------------------------
fresh_start()
things = [thing(n) for n in ("Ayoung", "Bold", "Cnone", "Dold", "Eolder",
                             "Fnone")]
conn = database(*things)
for slug, days in (("ayoung", 1), ("bold", 10), ("dold", 10), ("eolder", 20)):
    priced(conn, slug, days)
for held in ("Ayoung", "Bold", "Cnone"):
    holdings.set_count(conn, f"/Lotus/Upgrades/{held}", 0, 1)
order_of_asking = []
while (due := U.next_due(conn, 7, 6)) is not None:
    order_of_asking.append(due.slug)
    answers[address(due.slug)] = {"data": []}
    U.fetch(conn, due.unique_name)
    if len(order_of_asking) > len(things):
        break
check(order_of_asking == ["cnone", "bold", "fnone", "eolder", "dold"],
      f"order: {order_of_asking}")
conn.execute("UPDATE upgrade_prices SET fetched_at = datetime('now', '+2 days') "
             "WHERE slug = 'bold'")
conn.commit()
check(U.next_due(conn, 7, 6) == ("/Lotus/Upgrades/Bold", "bold", 10),
      "a time in the future counts as current")
conn.close()


# --- the settings -------------------------------------------------------------
class Cfg:
    def __init__(self, value):
        self.value = value

    def get(self, _key, default=None):
        return self.value


for value, expected in ((100, 10), (10, 10), (2, 2), (0.5, 0.5), (0, 1),
                        (-3, 1), ("5", 1), (True, 1), (math.inf, 1),
                        (math.nan, 1)):
    check(U.per_minute(Cfg(value)) == expected,
          f"per_minute {value!r}: {U.per_minute(Cfg(value))}")
for value, expected in ((1, 3), (3, 3), (14, 14), (90, 21), (0, 7), (-1, 7),
                        ("5", 7), (True, 7), (math.inf, 7), (math.nan, 7)):
    check(U.hold_days(Cfg(value)) == expected,
          f"hold_days {value!r}: {U.hold_days(Cfg(value))}")
for value, expected in ((True, True), (False, False), ("true", False),
                        ("false", False), ("off", False), (0, False),
                        (1, False)):
    check(U.enabled(Cfg(value)) is expected, f"enabled {value!r}")


class NoKey:
    def get(self, _key, default=None):
        return default


check(U.enabled(NoKey()) is True, "enabled without the key")
for value, expected in ((0.01, 1), (6, 6)):
    check(U.rotation_pause_hours(Cfg(value)) == expected
          and U.rotation_list_hours(Cfg(value)) == expected,
          f"the rotation's hours for {value!r}: "
          f"{U.rotation_pause_hours(Cfg(value))}, "
          f"{U.rotation_list_hours(Cfg(value))}")


# --- what one press of a price button asks -----------------------------------
class Row(NamedTuple):
    unique_name: str
    price: dict | None


def _stamp_days_ago(days: int) -> dict:
    then = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days)
    return {"fetched_at": then.strftime("%Y-%m-%d %H:%M:%S"),
            "tried_at": None, "state": "ok"}


# 90 old ones (the later the number, the older), then 60 without a price.
rows = ([Row(f"old{n:03}", _stamp_days_ago(10 + n)) for n in range(90)]
        + [Row(f"none{n:02}", None) for n in range(60)])
chosen = U.button_choice(rows, 7, 6)
check(U.BUTTON_MOST == 100 and len(chosen) == 100
      and chosen[:60] == [f"none{n:02}" for n in range(60)]
      and chosen[60:] == [f"old{n:03}" for n in range(89, 49, -1)],
      f"150 due rows: {len(chosen)}, {chosen[:3]}, {chosen[58:63]}")
check(len(U.button_choice(rows[:30] + [Row("fresh", _stamp_days_ago(1))],
                          7, 6)) == 30, "30 due rows")
defaults = config_mod.load()
check((U.enabled(defaults), U.per_minute(defaults), U.hold_days(defaults))
      == (True, 1, 7), "the values of config.example.toml")
check((U.enabled(None), U.per_minute(None), U.hold_days(None)) == (True, 1, 7),
      "without a config")

# --- the rotation -------------------------------------------------------------
from PySide6.QtWidgets import QApplication, QLabel, QPushButton  # noqa: E402

from ui.widgets import market_lookup  # noqa: E402
from ui.workers import price_rotation as R  # noqa: E402
from wft import net  # noqa: E402

app = QApplication.instance() or QApplication([])
now = [1000.0]
#: Every rotation of this run. One that is dropped is collected by whichever
#: thread happens to collect, and Qt objects must not die on a worker's.
kept: list = []


def world(*things, listed=True, held=(), **settings):
    """A configuration over a new data folder with these things, and a rotation
    on the test clock."""
    folder = pathlib.Path(tempfile.mkdtemp(prefix="wft-rotation-"))
    conn = dbq.connect(folder / "warframe.sqlite")
    conn.execute("INSERT INTO items(unique_name, name, category) "
                 "VALUES('/Lotus/Prime', 'Thing Prime', 'warframe')")
    catalogue.store(conn, list(things))
    if listed:
        U.keep_listed(conn, [{"gameRef": t.unique_name, "slug": t.name.lower()}
                             for t in things])
    for one in held:
        holdings.set_count(conn, one.unique_name, 0, 1)
    conn.commit()
    conn.close()
    cfg = config_mod.load()
    cfg.override("paths.data_dir", str(folder))
    for key, value in settings.items():
        cfg.override(f"sources.{key}", value)
    fresh_start()
    return cfg, rotation_for(cfg)


def rotation_for(cfg) -> R.PriceRotation:
    kept.append(R.PriceRotation(cfg, clock=lambda: now[0]))
    return kept[-1]


def settle(rotation) -> None:
    end = time.monotonic() + 10
    while rotation.busy and time.monotonic() < end:
        app.processEvents()
        time.sleep(0.005)
    check(not rotation.busy, "a request of the rotation did not end")


def age_turn(cfg, seconds=None) -> None:
    """Make the last request of any rotation `seconds` old, or forget it."""
    if not cfg.db_path.exists():
        return
    conn = dbq.connect(cfg.db_path)
    with contextlib.suppress(sqlite3.Error), conn:
        if seconds is None:
            conn.execute("DELETE FROM meta WHERE key = ?", (U.ASKED_STAMP,))
        else:
            conn.execute("UPDATE meta SET value = datetime('now', ?) "
                         "WHERE key = ?", (f"{-seconds} seconds", U.ASKED_STAMP))
    conn.close()


def step(rotation) -> bool:
    """One tick, a full interval after the one before."""
    age_turn(rotation.cfg)
    asked = rotation.tick()
    settle(rotation)
    return asked


def run_sql(cfg, sql: str) -> None:
    conn = dbq.connect(cfg.db_path)
    conn.execute(sql)
    conn.commit()
    conn.close()


bold = thing("Bold")
one_offer = {"data": [order(4, 0)]}

# One request a tick, the signal, the status, and nothing once all is current.
cfg, rotation = world(vitality, bold, held=(vitality,))
answers[address("vitality")] = answers[address("bold")] = one_offer
fetched: list = []
rotation.fetched.connect(fetched.append)
status = rotation.status()
check((status.due, status.total, status.ready, status.last_name)
      == (2, 2, True, None), f"status before: {status}")
check(step(rotation) and calls == [address("vitality")],
      f"the held thing first: {calls}")
check(fetched == [vitality.unique_name], f"fetched: {fetched}")
check(step(rotation) and calls[1:] == [address("bold")], f"then: {calls}")
check(not step(rotation) and len(calls) == 2, f"nothing due: {calls}")
status = rotation.status()
check((status.due, status.total, status.ready, status.fetching)
      == (0, 2, False, False) and status.last_name in ("Vitality", "Bold")
      and status.last_at is not None, f"status after: {status}")

# Switched off, a run that asks nobody, and after stop().
cfg, rotation = world(vitality, market_rotation=False)
check(not step(rotation) and not calls, f"switched off: {calls}")
check(rotation.status().enabled is False, "status of one switched off")
cfg, rotation = world(vitality)
net.ask_nobody("this check")
try:
    check(not step(rotation) and not calls, f"ask_nobody: {calls}")
finally:
    net._asks_nobody = ""
rotation.stop()
check(not step(rotation) and not calls, f"after stop: {calls}")

# A refusal: nothing until the pause is over.
cfg, rotation = world(vitality, bold)
answers[address("bold")] = market.MarketRefused("429", 429)
answers[address("vitality")] = one_offer
check(step(rotation) and calls == [address("bold")], f"refused: {calls}")
check(not step(rotation) and len(calls) == 1 and rotation.status().paused,
      f"asked during the pause: {calls}")
answers[address("bold")] = one_offer
market._refused_at -= 7 * 3600
run_sql(cfg, "UPDATE meta SET value = datetime('now', '-7 hours') "
             f"WHERE key = '{market.REFUSED_STAMP}'")
check(step(rotation) and len(calls) == 2, f"after the pause: {calls}")

# No answer: a quarter of an hour.
cfg, rotation = world(vitality)
answers[address("vitality")] = market.MarketUnreachable("no network")
now[0] = 1000.0
check(step(rotation) and len(calls) == 1, f"first request: {calls}")
now[0] = 1000.0 + R.OFFLINE_WAIT_SECONDS - 1
check(not step(rotation) and len(calls) == 1
      and rotation.status().offline_until is not None,
      f"asked again too early: {calls}")
now[0] = 1000.0 + R.OFFLINE_WAIT_SECONDS
check(R.OFFLINE_WAIT_SECONDS >= 900, "the wait is shorter than 15 minutes")
check(step(rotation) and len(calls) == 2, f"not asked again: {calls}")

# Two ticks while a request hangs.
cfg, rotation = world(vitality, bold)
release = threading.Event()


def hangs():
    release.wait(10)
    return one_offer


answers[address("bold")] = hangs
check(rotation.tick() and rotation.busy, "the first tick")
check(not rotation.tick(), "a second request beside an open one")
check(rotation.status().fetching, "status of an open request")
release.set()
settle(rotation)
check(calls == [address("bold")], f"requests: {calls}")

# Two programs on one database: one pace between them.
cfg, rotation = world(vitality, bold)
answers[address("vitality")] = answers[address("bold")] = one_offer
other_cfg = config_mod.load()
other_cfg.override("paths.data_dir", str(cfg.db_path.parent))
other = rotation_for(other_cfg)
interval = rotation.interval_ms() / 1000
check(rotation.tick(), "the first of two")
settle(rotation)
check(not other.tick() and len(calls) == 1, f"the second at once: {calls}")
age_turn(cfg, round(interval * U.TURN_SHARE) - 10)
check(not other.tick() and len(calls) == 1, f"the second too early: {calls}")
age_turn(cfg, round(interval * U.TURN_SHARE) + 2)
check(other.tick(), "the second after three quarters of the interval")
settle(other)
check(len(calls) == 2, f"the two: {calls}")

# One alone asks at every tick, the timer a little early included.
for seconds in (interval, interval - 1):
    cfg, rotation = world(vitality)
    answers[address("vitality")] = one_offer
    check(rotation.tick(), "the tick before")
    settle(rotation)
    run_sql(cfg, "DELETE FROM upgrade_prices")
    age_turn(cfg, round(seconds))
    check(rotation.tick(), f"alone, {seconds} s after the last request")
    settle(rotation)
    check(len(calls) == 2, f"alone: {calls}")

# The stored time: in the future it holds nothing back, and a database that
# takes no note means no request.
conn = database(vitality)
at = datetime.datetime(2026, 1, 2, 12, 0, tzinfo=datetime.timezone.utc)
later = datetime.timedelta(seconds=44), datetime.timedelta(seconds=45)
check(U.claim_turn(conn, 60, at), "the first turn")
check(not U.claim_turn(conn, 60, at + later[0]), "a turn after 44 of 60 s")
check(U.claim_turn(conn, 60, at + later[1]), "no turn after 45 of 60 s")
check(U.claim_turn(conn, 60, at - datetime.timedelta(days=1)),
      "a time in the future holds back")
conn.close()
path = home / f"prices-{_databases}.sqlite"
conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
check(not U.claim_turn(conn, 60, at + datetime.timedelta(days=2)),
      "a turn on a read-only database")
conn.close()
cfg, rotation = world(vitality)
answers[address("vitality")] = one_offer
blocker = dbq.connect(cfg.db_path)
blocker.execute("BEGIN IMMEDIATE")
started = time.monotonic()
check(not rotation.tick() and not rotation.busy and not calls,
      f"asked without the note: {calls}")
check(time.monotonic() - started < 1,
      "the tick waited for a database another writer holds: "
      f"{time.monotonic() - started:.1f} s")
blocker.rollback()
blocker.close()

# A page's price button, with a tick from inside its run.
cfg, rotation = world(vitality)
answers[address("vitality")] = one_offer


class Page(market_lookup.MarketLookup):
    def __init__(self, cfg):
        self.init_market_lookup()
        self.cfg, self.conn = cfg, dbq.connect(cfg.db_path)
        self.button, self.note = QPushButton("Look"), QLabel("")
        self._market_widgets["list"] = market_lookup.MarketRow(
            self.button, self.note, QPushButton("Again"))
        self.button.clicked.connect(lambda: None)

    def refresh(self):
        pass

    def _lookup_plan(self, uniques, max_age_hours=None):
        return market.LookupPlan({}, list(uniques), False)


during: list = []
real_price_for = market.price_for
market.price_for = lambda *a, **k: during.append(
    (market_lookup.running(), rotation.tick(), rotation.status().held_back))
try:
    page = Page(cfg)
    page._fetch_prices(["/Lotus/Part"], "list", 1)
finally:
    market.price_for = real_price_for
page.conn.close()
check(during == [(True, False, True)] and not calls,
      f"during a price button: {during}, {calls}")
check(not market_lookup.running() and step(rotation), "after the price button")

# The pace.
for value, expected in ((10, 6000), (100, 6000), (1, 60000), (0, 60000),
                        ("fast", 60000), (2, 30000), (1e-9, 2**31 - 1)):
    cfg, rotation = world(vitality, market_rotation_per_minute=value)
    rotation.start()
    check(rotation.timer.interval() == expected,
          f"pace {value!r}: {rotation.timer.interval()} ms")
    rotation.stop()
cfg, rotation = world(vitality, market_rotation=False)
rotation.start()
cfg.override("sources.market_rotation_per_minute", 10)
rotation.tick()
check(rotation.timer.interval() == 6000, "a new pace is taken over at a tick")
cfg.override("sources.market_rotation_per_minute", 2)
rotation.settings_changed()
check(rotation.timer.interval() == 30000, "and when Settings says so")
rotation.stop()

# The item list: at most once in its time, also when the request fails.
prime = {"gameRef": "/Lotus/Prime", "slug": "thing_prime_set", "id": "1",
         "tags": ["set"]}
listed_row = {"gameRef": vitality.unique_name, "slug": "vitality"}
cfg, rotation = world(vitality, listed=False)
answers["/items"] = market.MarketError("500", 500)
check(step(rotation) and calls == ["/items"], f"the list: {calls}")
check(not step(rotation) and len(calls) == 1, f"the list again: {calls}")
check(not step(rotation_for(cfg)) and len(calls) == 1,
      f"the list again after a restart: {calls}")
run_sql(cfg, "UPDATE meta SET value = datetime('now', '-25 hours') "
             f"WHERE key = '{U.LIST_TRIED_STAMP}'")
answers["/items"] = {"data": [prime, listed_row]}
answers[address("vitality")] = one_offer
check(step(rotation) and calls[1:] == ["/items"], f"the list a day later: {calls}")
check(step(rotation) and calls[2:] == [address("vitality")],
      f"a price after the list: {calls}")

# An old list is asked for only for something held that it lacks.
for held, expected in (((), []), ((bold,), ["/items"])):
    cfg, rotation = world(vitality, bold, listed=False, held=held)
    run_sql(cfg, "INSERT INTO market_upgrades VALUES("
                 f"'{vitality.unique_name}', 'vitality', 'mod', 10)")
    run_sql(cfg, "INSERT INTO upgrade_prices(slug, fetched_at) "
                 "VALUES('vitality', datetime('now'))")
    run_sql(cfg, "INSERT OR REPLACE INTO meta VALUES("
                 f"'{market.CATALOGUE_STAMP}', datetime('now', '-25 hours'))")
    answers["/items"] = market.MarketError("500", 500)
    step(rotation)
    check(calls == expected, f"an old list, held {len(held)}: {calls}")

# Without a database nothing is asked and none is made.
cfg, rotation = world(vitality)
cfg.db_path.unlink()
check(not step(rotation) and not calls and not cfg.db_path.exists()
      and rotation.status().total == 0, "without a database")

for problem in problems:
    print("FAIL:", problem)
# --- an entry the market keeps under an id of its own -------------------------
def export(key: str, name: str, special=None):
    return catalogue.Upgrade(f"/Export/{key}", name, "mod", 10, None, None,
                             special)


def listing(ref: str, name: str, slug: str) -> dict:
    return {"gameRef": ref, "slug": slug, "maxRank": 10, "tags": ["mod"],
            "i18n": {"en": {"name": name}}}


def names(conn, table: str) -> list:
    return sorted(r[0] for r in conn.execute(f"SELECT unique_name FROM {table}"))


conn = dbq.connect(home / "twins.sqlite")
catalogue.store(conn, [export("Reflex", "Reflex"), export("Glide", "Glide", "flawed"),
                       export("Real", "Twice"), export("Ghost", "Twice")])
entries = [listing("/Market/Reflex", "reflex", "reflex"),
           listing("/Market/Glide", "Glide", "glide"),
           listing("/Export/Real", "Twice", "twice"),
           listing("/Market/Twice", "Twice", "twice_market")]
for turn in (1, 2):
    U.keep_listed(conn, entries)
    check(U.listed(conn, "/Export/Reflex")["slug"] == "reflex"
          and catalogue.get(conn, "/Market/Reflex") is None,
          f"the twin did not take the entry, turn {turn}")
    check(catalogue.resolve(conn, "/Market/Reflex") == "/Export/Reflex"
          and catalogue.resolve(conn, "/Market/Twice") == "/Export/Ghost"
          and catalogue.resolve(conn, "/Market/Glide") == "/Market/Glide"
          and catalogue.resolve(conn, "/Nowhere") == "/Nowhere",
          f"aliases after keep_listed, turn {turn}")
    check(catalogue.get(conn, "/Market/Glide")["origin"] == "market",
          "a flawed namesake took the entry")
    # The one other namesake off the list is the twin of the market's second.
    check(U.listed(conn, "/Export/Ghost")["slug"] == "twice_market",
          f"the second entry of a name, turn {turn}")

# A row the market alone had gives way, with what is held and its price.
conn.execute("DELETE FROM market_upgrades")
catalogue.write(conn, [U.market_thing("/Market/Reflex", "Reflex", "mod", 10)])
U.list_thing(conn, "/Market/Reflex", "reflex", "mod", 10)
holdings.set_count(conn, "/Market/Reflex", 3, 2)
conn.execute("INSERT INTO upgrade_prices(slug, rank0_min, fetched_at) "
             "VALUES('reflex', 7, datetime('now'))")
U.keep_listed(conn, entries)
check(holdings.held(conn, "/Export/Reflex") == {3: 2}
      and U.stored(conn, "/Export/Reflex")["rank0_min"] == 7
      and catalogue.get(conn, "/Market/Reflex") is None
      and "/Market/Reflex" not in names(conn, "market_upgrades"),
      "what was held or priced did not move to the twin")
# A count or a backup that names the market's id lands on the twin.
holdings.set_count(conn, "/Market/Reflex", 2, 4)
holdings.put_back(conn, [
    {"unique_name": "/Market/Reflex", "rank": 1, "count": 2},
    {"unique_name": "/Export/Reflex", "rank": 1, "count": 3}], replace=False)
check(holdings.held(conn, "/Export/Reflex") == {1: 5, 2: 4, 3: 2},
      f"an id of the market: {holdings.held(conn, '/Export/Reflex')}")
# A thing of the game data under that id ends the alias.
catalogue.write(conn, [catalogue.Upgrade("/Market/Reflex", "Reflex II", "mod",
                                         10, None, None, None)])
check(catalogue.resolve(conn, "/Market/Reflex") == "/Market/Reflex"
      and not conn.execute("SELECT 1 FROM upgrade_aliases WHERE alias = "
                           "'/Market/Reflex'").fetchone(),
      "the alias of an id that names a thing of its own")
conn.close()

# The same way for a price that comes in a file.
for had_row in (False, True):
    conn = dbq.connect(home / f"twin-file-{had_row}.sqlite")
    catalogue.store(conn, [export("Reflex", "Reflex")])
    if had_row:
        catalogue.write(conn, [U.market_thing("/Market/Reflex", "Reflex",
                                              "mod", 10)])
        U.list_thing(conn, "/Market/Reflex", "reflex", "mod", 10)
        holdings.set_count(conn, "/Market/Reflex", 0, 1)
    written = T.apply_prices(conn, [{
        "unique_name": "/Market/Reflex", "name": "Reflex", "kind": "mod",
        "slug": "reflex", "max_rank": 10, "rank0_min": 5, "rank0_count": 4,
        "max_min": None, "max_count": 0,
        "fetched_at": "2026-01-02T00:00:00Z"}], "file")
    check(written == 1 and U.stored(conn, "/Export/Reflex")["rank0_min"] == 5
          and names(conn, "upgrades") == ["/Export/Reflex"]
          and names(conn, "market_upgrades") == ["/Export/Reflex"]
          and holdings.held(conn, "/Export/Reflex")
          == ({0: 1} if had_row else {}),
          f"a price in a file and the twin, row there before: {had_row}")
    conn.close()

print(f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
