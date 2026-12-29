#!/usr/bin/env python3
"""The file of holdings and prices of mods and arcanes (wft/upgrades/transfer).

What `load` refuses, what an import writes and takes back, which price wins,
the prices a release brings, and `wf upgrades` in a home of its own. Nothing
here asks a service or touches the file that ships.

Run: python3 tests/test_upgrade_transfer.py
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import sqlite3
import subprocess
import sys
import tempfile

import pin_language  # noqa: E402,F401  the interface in English
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ["XDG_CONFIG_HOME"] = tempfile.mkdtemp(prefix="wft-config-")
os.environ["XDG_DATA_HOME"] = tempfile.mkdtemp(prefix="wft-data-")

from wft.data import db as dbq  # noqa: E402
from wft.market import upgrades as market  # noqa: E402
from wft.upgrades import catalogue, holdings  # noqa: E402
from wft.upgrades import transfer as T  # noqa: E402

problems: list[str] = []


def check(ok, text):
    if not ok:
        problems.append(text)


home = pathlib.Path(tempfile.mkdtemp(prefix="wft-upgrade-transfer-"))


def thing(name: str, kind: str = "mod", max_rank: int = 10, special=None,
          unique: str | None = None):
    return catalogue.Upgrade(unique or f"/Lotus/Upgrades/{name}", name, kind,
                             max_rank, None, None, special)


VITALITY = thing("Vitality")
PARRY_A = thing("Parry", max_rank=3, unique="/Lotus/Upgrades/ParryA")
PARRY_B = thing("Parry", max_rank=5, unique="/Lotus/Upgrades/ParryB")
ENERGIZE = thing("Energize", "arcane", 5)
VARIANT = thing("Variant", special="variant")
THINGS = [VITALITY, PARRY_A, PARRY_B, ENERGIZE, VARIANT]
V, A, B, E = (t.unique_name for t in THINGS[:4])

_databases = 0


def database(things=THINGS) -> sqlite3.Connection:
    global _databases
    _databases += 1
    conn = dbq.connect(home / f"transfer-{_databases}.sqlite")
    catalogue.store(conn, list(things))
    conn.commit()
    return conn


def document(**parts) -> dict:
    return {"format": T.FORMAT, "version": T.VERSION, **parts}


def written(data, name: str = "file.json") -> pathlib.Path:
    path = home / name
    path.write_text(data if isinstance(data, str) else json.dumps(data),
                    encoding="utf-8")
    return path


def loaded(**parts) -> T.Transfer:
    return T.load(written(document(**parts)))


def row(unique, rank, count) -> dict:
    return {"unique_name": unique, "rank": rank, "count": count}


def section(*rows, complete=False, read_at=None) -> dict:
    return {"complete": complete, "read_at": read_at, "rows": list(rows)}


def price(unique, slug, fetched="2026-01-02T03:04:05Z", kind="mod",
          max_rank=10, low=4, **more) -> dict:
    return {"unique_name": unique, "slug": slug, "kind": kind,
            "max_rank": max_rank, "rank0_min": low, "rank0_count": 3,
            "max_min": None, "max_count": 0, "fetched_at": fetched, **more}


def prices(*rows, written_at="2026-01-03T00:00:00Z") -> dict:
    return {"written_at": written_at, "rows": list(rows)}


def stored(conn) -> list[tuple]:
    return [tuple(r) for r in conn.execute(
        "SELECT unique_name, rank, count FROM owned_upgrades "
        "ORDER BY unique_name, rank")]


def price_rows(conn) -> list[tuple]:
    return [tuple(r) for r in conn.execute(
        "SELECT m.unique_name, m.slug, m.kind, m.max_rank, p.rank0_min, "
        "p.rank0_count, p.max_min, p.max_count, p.fetched_at "
        "FROM market_upgrades m JOIN upgrade_prices p ON p.slug = m.slug "
        "ORDER BY m.unique_name")]


# --- what load refuses --------------------------------------------------------
def refused(data) -> str:
    try:
        T.load(written(data))
    except T.TransferError as exc:
        return str(exc)
    return ""


for label, data in (
        ("not JSON", "{"),
        ("not an object", "[1]"),
        ("another format", {"format": "x", "version": 1}),
        ("no format", {"version": 1}),
        ("another version", {"format": T.FORMAT, "version": 2}),
        ("a version as text", {"format": T.FORMAT, "version": "1"}),
        ("holdings as a list", document(holdings=[])),
        ("an unknown kind", document(holdings={"relic": section()})),
        ("no rows", document(holdings={"mod": {"complete": True}})),
        ("no word on completeness", document(holdings={"mod": {"rows": []}})),
        ("completeness as text",
         document(holdings={"mod": {"complete": "yes", "rows": []}})),
        ("a read_at that is none",
         document(holdings={"mod": section(read_at="yesterday")})),
        ("prices without rows", document(prices={})),
        ("a written_at that is none",
         document(prices=prices(written_at="soon")))):
    check(refused(data), f"load took {label}")
try:
    T.load(home / "no-such-file.json")
    check(False, "load took a missing file")
except T.TransferError:
    pass

for label, entry in (
        ("no object", "x"), ("no name", {"rank": 0, "count": 1}),
        ("no rank", {"unique_name": V, "count": 1}),
        ("a negative rank", row(V, -1, 1)), ("a rank as text", row(V, "0", 1)),
        ("a negative count", row(V, 0, -1)), ("half a copy", row(V, 0, 1.5)),
        ("true as a count", row(V, 0, True))):
    got = loaded(holdings={"mod": section(entry)})
    check(len(got.problems) == 1 and not got.holdings["mod"]["rows"],
          f"a holding with {label}: {got.problems}")
got = loaded(holdings={"mod": section(row(V, 0, 1), row(V, 0, 2))})
check(len(got.problems) == 1, "a rank named twice")
got = loaded(holdings={"mod": section(row(V, None, 2))})
check(got.holdings["mod"]["rows"] == {(V, holdings.UNKNOWN_RANK): 2},
      "a rank of null")

good = price(V, "vitality")
for label, entry in (
        ("no object", 1), ("no name", {**good, "unique_name": ""}),
        ("a slug with a slash", {**good, "slug": "a/b"}),
        ("a slug of dots", {**good, "slug": ".."}),
        ("no kind", {**good, "kind": "relic"}),
        ("a negative price", {**good, "rank0_min": -4}),
        ("a negative count", {**good, "max_count": -1}),
        ("no count", {**good, "rank0_count": None}),
        ("no time", {**good, "fetched_at": None}),
        ("a time that is none", {**good, "fetched_at": "2026-01-02"})):
    got = loaded(prices=prices(entry))
    check(len(got.problems) == 1 and not got.prices,
          f"a price with {label}: {got.problems}")
got = loaded(prices=prices(good, good))
check(len(got.problems) == 1 and len(got.prices) == 1, "a price named twice")
check(loaded() == ({}, [], None, []), "a file with neither section")

# --- rows that cannot be written -------------------------------------------
conn = database()
bad = loaded(holdings={"mod": section(row(V, 11, 1), row(E, 0, 1),
                                      row("/Lotus/Nothing", 0, 1),
                                      row(V, 0, 1), complete=True)},
             prices=prices(price("/Lotus/Nameless", "nameless")))
plan = T.preview(conn, bad)
check(sorted(plan["unknown"]) == ["/Lotus/Nameless", "/Lotus/Nothing"]
      and len(plan["blocking"]) == 2 and len(plan["problems"]) == 4,
      f"problems: {plan}")
try:
    T.apply_holdings(conn, bad, "file")
    check(False, "rows that cannot be written were passed over")
except T.TransferError:
    pass
check(not stored(conn), "something was written")
check(T.apply_prices(conn, bad.prices, "file") == 0,
      "a price of an unknown thing without a name was stored")
broken = loaded(holdings={"mod": section(row(V, 0, -1), complete=True)})
try:
    T.apply_holdings(conn, broken, "file")
    check(False, "a file with a broken row was written")
except T.TransferError:
    pass

# --- complete replaces, incomplete adds ---------------------------------------
conn = database()
holdings.set_count(conn, V, 0, 2)
holdings.set_count(conn, A, 1, 1)
holdings.set_count(conn, E, 0, 4)
before = stored(conn)
some = loaded(holdings={"mod": section(row(V, 10, 1), row(A, 1, 0), row(B, 5, 2),
                                       read_at="2026-01-02T12:00:00Z")})
plan = T.preview(conn, some)
check((plan["new"], plan["changed"], plan["zeroed"]) == (2, 0, 0),
      f"preview, incomplete: {plan}")
check(stored(conn) == before, "preview wrote")
ids = T.apply_holdings(conn, some, T.SOURCE)
check(stored(conn) == sorted(before + [(V, 10, 1), (B, 5, 2)]),
      f"incomplete: {stored(conn)}")
check(len(ids) == 1 and holdings.totals(conn, "mod").read_at
      == "2026-01-02 12:00:00", "the time of the reading")
dbq.undo_import(conn, ids[0])
check(stored(conn) == before, f"incomplete, undone: {stored(conn)}")

whole = loaded(holdings={"mod": section(row(B, 5, 2), row(V, 0, 3),
                                        complete=True),
                         "arcane": section(row(E, 5, 1))})
plan = T.preview(conn, whole)
check((plan["new"], plan["changed"], plan["zeroed"]) == (2, 1, 1),
      f"preview, complete: {plan}")
ids = T.apply_holdings(conn, whole, T.SOURCE)
check(len(ids) == 2 and stored(conn) == sorted(
    [(B, 5, 2), (V, 0, 3), (E, 0, 4), (E, 5, 1)]), f"complete: {stored(conn)}")
# 2 things of one name are told apart by their unique_name.
check(holdings.held(conn, A) == {} and holdings.held(conn, B) == {5: 2},
      "2 mods of one name were mixed")
for import_id in reversed(ids):
    dbq.undo_import(conn, import_id)
check(stored(conn) == before, f"complete, undone: {stored(conn)}")

# --- prices: the newer one stays -----------------------------------------------
conn = database()
first = price(V, "vitality", "2026-01-02T03:04:05+01:00")
check(T.apply_prices(conn, [first], "file") == 1, "a first price")
got = conn.execute("SELECT * FROM upgrade_prices").fetchone()
check((got["fetched_at"], got["origin"], got["state"], got["tried_at"])
      == ("2026-01-02 02:04:05", "file", "ok", None), f"stored: {dict(got)}")
check(T.apply_prices(conn, [price(V, "vitality", low=9)], "file") == 1,
      "a newer price")
for older in ("2026-01-02T03:04:05Z", "2025-12-01T00:00:00Z"):
    check(T.apply_prices(conn, [price(V, "vitality", older, low=1)], "file") == 0,
          f"a price of {older} replaced a newer one")
check(market.stored(conn, V)["rank0_min"] == 9, "the newer price is gone")
plan = T.preview(conn, loaded(prices=prices(
    price(V, "vitality", low=1), price(A, "parry_a", max_rank=3),
    price(VARIANT.unique_name, "variant"))))
check((plan["prices_newer"], plan["prices_older"], plan["prices_ignored"])
      == (1, 1, 1), f"preview of prices: {plan}")

# A price fetched after a failed request answers it; an older one does not.
conn.execute("UPDATE upgrade_prices SET state = 'error', "
             "tried_at = '2026-02-01 00:00:00'")
conn.commit()
T.apply_prices(conn, [price(V, "vitality", "2026-01-20T00:00:00Z")], "file")
check(market.stored(conn, V)["state"] == "error", "an old price hid an error")
T.apply_prices(conn, [price(V, "vitality", "2026-02-02T00:00:00Z")], "file")
check(market.stored(conn, V)["state"] == "ok", "the error stayed")

# The listed slug wins, and a time in the future counts as now.
T.apply_prices(conn, [price(V, "other", "2999-01-01T00:00:00Z", low=7)], "file")
got = market.stored(conn, V)
check(got["slug"] == "vitality" and got["rank0_min"] == 7
      and got["fetched_at"] < "2999" and not market.is_old(got, 1),
      f"a time in the future: {dict(got)}")

# A thing only the market knows comes in with its price, and can be held.
conn = database()
only = price("/Lotus/Upgrades/Mods/Maglev", "maglev", max_rank=5, name="Maglev")
both = loaded(holdings={"mod": section(row(only["unique_name"], 5, 1))},
              prices=prices(only))
plan = T.preview(conn, both)
check(not plan["problems"] and plan["new"] == 1, f"a market thing: {plan}")
T.apply_prices(conn, both.prices, "file")
T.apply_holdings(conn, both, T.SOURCE)
got = catalogue.get(conn, only["unique_name"])
check(got is not None and (got["origin"], got["name"], got["max_rank"])
      == ("market", "Maglev", 5)
      and market.listed(conn, only["unique_name"])["slug"] == "maglev"
      and holdings.held(conn, only["unique_name"]) == {5: 1},
      "a thing only the market knows")

# --- the prices a release brings -----------------------------------------------
T.SHIPPED_FILE = home / "shipped.json"
conn = database()
check(T.load_shipped(conn) == 0, "a missing shipped file")
written(document(prices=prices(written_at=None)), "shipped.json")
check(T.load_shipped(conn) == 0, "an empty shipped file")
written(document(prices=prices(price(V, "vitality"))), "shipped.json")
check(T.load_shipped(conn) == 1, "the shipped prices")
check(market.stored(conn, V)["origin"] == "shipped", "their origin")
conn.execute("DELETE FROM upgrade_prices")
conn.commit()
check(T.load_shipped(conn) == 0 and not price_rows(conn),
      "the same file was taken in twice")
written(document(prices=prices(price(V, "vitality"),
                               written_at="2026-01-04T00:00:00Z")),
        "shipped.json")
check(T.load_shipped(conn) == 1, "a new file")


class Cfg:
    db_path = home / "at-start.sqlite"


written("{", "shipped.json")
T.load_shipped_at_start(Cfg())                  # must not raise
written(document(prices=prices(written_at=None)), "shipped.json")
T.load_shipped_at_start(Cfg())
check(not Cfg.db_path.exists(), "an empty file created a database")
written(document(prices=prices(price(V, "vitality", name="Vitality"))),
        "shipped.json")
T.load_shipped_at_start(Cfg())
check(Cfg.db_path.exists(), "a first start takes no prices")
T.SHIPPED_FILE = ROOT / "wft" / "data" / "upgrade_prices.json"
shipped = T.load(T.SHIPPED_FILE)
check(not shipped.problems and not shipped.holdings,
      f"the file that ships: {shipped.problems[:3]}")

# --- write, load, apply -------------------------------------------------------
conn = database()
T.apply_prices(conn, [
    price(V, "vitality"), price(A, "parry_a", max_rank=3, low=None),
    price(E, "energize", kind="arcane", max_rank=5),
    price(B, "parry_b", max_rank=5),
    price("/Lotus/Upgrades/Mods/Maglev", "maglev", max_rank=5, name="Maglev")],
    "file")
conn.execute("UPDATE upgrade_prices SET state = 'error' WHERE slug = 'parry_b'")
conn.execute("INSERT INTO upgrade_prices(slug, state) VALUES('untried', 'error')")
conn.commit()
out = home / "out.json"
check(T.write_prices(conn, out) == 4, "the count of prices written")
again = T.load(out)
check(not again.problems and again.written_at.endswith("Z")
      and all(r["fetched_at"] == "2026-01-02T00:00:00Z" for r in again.prices),
      f"the file written, the day and no time of it: {again}")
empty = database([])
check(T.apply_prices(empty, again.prices, "file") == 4, "into an empty database")
# The same prices, of the same day: the file does not say the time.
expected = [(*r[:-1], r[-1][:10] + " 00:00:00")
            for r in price_rows(conn) if r[1] != "parry_b"]
check(price_rows(empty) == expected,
      f"round trip: {price_rows(empty)} != {expected}")
check(catalogue.get(empty, A)["name"] == "Parry", "the name of a brought thing")

# --- the holdings written ------------------------------------------------------
conn = database()
held_file = home / "holdings.json"
check(T.write_holdings(conn, held_file) == 0, "the count of an empty database")
got = T.load(held_file)
check(not got.problems and not got.prices
      and got.holdings == {k: {"complete": True, "read_at": None, "rows": {}}
                           for k in catalogue.KINDS},
      f"nothing held, written: {got}")

T.apply_holdings(conn, loaded(holdings={"mod": section(
    row(V, 10, 1), row(V, 0, 3), row(B, None, 2),
    read_at="2026-01-02T12:00:00Z")}), T.SOURCE)
holdings.set_count(conn, E, 0, 4)
check(T.write_holdings(conn, held_file) == 4, "the count of rows")
data = json.loads(held_file.read_text(encoding="utf-8"))
mods = data["holdings"]["mod"]
check(list(data["holdings"]) == list(catalogue.KINDS)
      and data["written_at"].endswith("Z")
      and mods["read_at"] == "2026-01-02T12:00:00Z"
      and "read_at" not in data["holdings"]["arcane"], f"the head: {data}")
check([(r["unique_name"], r["name"], r["rank"], r["count"], r["max_rank"])
       for r in mods["rows"]] == [(B, "Parry", None, 2, 5),
                                  (V, "Vitality", 0, 3, 10),
                                  (V, "Vitality", 10, 1, 10)],
      f"order, names and the unknown rank: {mods['rows']}")
got = T.load(held_file)
plan = T.preview(conn, got)
check(not got.problems and not plan["problems"]
      and (plan["new"], plan["changed"], plan["zeroed"], plan["unchanged"])
      == (0, 0, 0, 4), f"read back into the same database: {plan}")
empty = database()
T.apply_holdings(empty, got, T.SOURCE)
check(stored(empty) == stored(conn), f"into an empty database: {stored(empty)}")

# --- the command ----------------------------------------------------------------
cli = home / "cli"
env = dict(os.environ, HOME=str(cli), XDG_CONFIG_HOME=str(cli / "config"),
           XDG_DATA_HOME=str(cli / "data"))


def wf(*arguments) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(ROOT / "bin" / "wf"), "upgrades",
                           *arguments], capture_output=True, text=True, env=env)


def held_by_command() -> tuple:
    """Rows held, prices a file brought, imports. The command is the real one
    and takes in the prices that ship, so those are not counted here: the file
    is empty in one build and holds some 1,600 prices in the next."""
    path = next(cli.rglob("*.sqlite"))
    with sqlite3.connect(path) as raw:
        return (raw.execute("SELECT COUNT(*) FROM owned_upgrades").fetchone()[0],
                raw.execute("SELECT COUNT(*) FROM upgrade_prices "
                            "WHERE origin != 'shipped'").fetchone()[0],
                raw.execute("SELECT COUNT(*) FROM imports").fetchone()[0])


# A thing of the test's own: one the shipped file names would keep its price.
only = price("/Lotus/Upgrades/Mods/OfTheTest", "of_the_test", max_rank=5,
             name="Of The Test")
check(only["slug"] not in {r["slug"] for r in shipped.prices},
      "the thing of the test is in the shipped file")
source = written(document(
    holdings={"mod": section(row(only["unique_name"], 5, 2), complete=True)},
    prices=prices(only)), "cli.json")
done = wf("import", str(source), "--dry-run")
check(done.returncode == 0 and "1 new" in done.stdout
      and "Dry run" in done.stdout, f"dry run: {done.stdout}{done.stderr}")
check(held_by_command() == (0, 0, 0), f"a dry run wrote: {held_by_command()}")
unknown = written(document(holdings={"mod": section(
    row(only["unique_name"], 5, 2), row("/Lotus/Nothing", 0, 1))},
    prices=prices(only)), "unknown.json")
done = wf("import", str(unknown))
check(done.returncode != 0 and "/Lotus/Nothing" in done.stdout
      and held_by_command() == (0, 0, 0), f"an unknown name: {done.stdout}")
done = wf("import", str(source))
check(done.returncode == 0 and held_by_command() == (1, 1, 1),
      f"import: {done.stdout}{done.stderr} {held_by_command()}")
done = wf("import", str(unknown), "--skip-unknown")
check(done.returncode == 0 and held_by_command() == (1, 1, 2),
      f"skip unknown: {done.stdout}{done.stderr}")
done = wf("import", str(written("{", "broken.json")))
check(done.returncode != 0 and "not JSON" in done.stderr
      and "Traceback" not in done.stderr, f"a broken file: {done.stderr}")
done = wf("status")
check(done.returncode == 0 and "mods: 1 held, 2 copies" in done.stdout
      and re.search(r"prices: \d+ \((\d+ shipped, )?1 file(, \d+ shipped)?\)",
                    done.stdout), f"status: {done.stdout}{done.stderr}")
done = wf("write-prices", str(home / "cli-out.json"))
check(done.returncode == 0
      and {r["slug"] for r in T.load(home / "cli-out.json").prices}
      - {r["slug"] for r in shipped.prices} == {only["slug"]},
      f"write-prices: {done.stdout}{done.stderr}")

done = wf("write-holdings", str(home / "cli-held.json"))
check(done.returncode == 0 and "Wrote 1 row(s) of mods and arcanes to"
      in done.stdout, f"write-holdings: {done.stdout}{done.stderr}")
done = wf("write-holdings", str(home / "no-such-folder" / "file.json"))
check(done.returncode == 1 and "Could not write" in done.stderr
      and "Traceback" not in done.stderr, f"a path that fails: {done.stderr}")

# --- an id of the market's own, and its twin ---------------------------------
REFLEX = thing("Reflex", unique="/Lotus/Export/Reflex")
SUB = "/Lotus/Market/ReflexSub"
line = {"unique_name": SUB, "name": "Reflex", "kind": "mod", "slug": "reflex",
        "max_rank": 10, "rank0_min": 5, "rank0_count": 4, "max_min": None,
        "max_count": 0, "fetched_at": "2026-01-02T00:00:00Z"}
held_rows = section(row(SUB, 0, 2), row(REFLEX.unique_name, 0, 1),
                    complete=True)
both = loaded(holdings={"mod": held_rows},
              prices={"written_at": "2026-01-03T00:00:00Z", "rows": [line]})
alone = loaded(holdings={"mod": held_rows})

conn = database([REFLEX])
plan = T.preview(conn, alone)
check(plan["unknown"] == [SUB], f"without prices and alias: {plan}")
plan = T.preview(conn, both)
check(not plan["problems"] and plan["new"] == 1 and plan["prices_newer"] == 1,
      f"the preview of a market id: {plan}")
check(not stored(conn) and catalogue.resolve(conn, SUB) == SUB,
      "the preview wrote")
T.apply_prices(conn, both.prices, "file")
T.apply_holdings(conn, both, "file")
check(holdings.held(conn, REFLEX.unique_name) == {0: 3}
      and catalogue.get(conn, SUB) is None
      and market.stored(conn, REFLEX.unique_name)["rank0_min"] == 5,
      f"rows of one thing were not added up: {stored(conn)}")
check(catalogue.resolve(conn, SUB) == REFLEX.unique_name, "no alias")
plan = T.preview(conn, alone)
check(not plan["problems"] and plan["unchanged"] == 1,
      f"the same file without prices, the alias stored: {plan}")
T.apply_holdings(conn, alone, "file")
check(holdings.held(conn, REFLEX.unique_name) == {0: 3}, "read again")

# A row only the market had, with copies, before the file arrives.
conn = database([REFLEX])
catalogue.write(conn, [market.market_thing(SUB, "Reflex", "mod", 10)])
market.list_thing(conn, SUB, "reflex", "mod", 10)
holdings.set_count(conn, SUB, 0, 3)
plan = T.preview(conn, both)
check((plan["new"], plan["changed"], plan["zeroed"], plan["unchanged"])
      == (0, 0, 0, 1), f"the preview before the row gives way: {plan}")

for problem in problems:
    print("FAIL:", problem)
print(f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
