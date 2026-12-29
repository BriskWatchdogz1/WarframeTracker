#!/usr/bin/env python3
"""Mods and arcanes (wft/upgrades): catalogue, holdings, worth and lists.

Hand-made manifest entries for every rule, and, where the game's data is there,
a build from the downloaded manifests into a temporary directory.

Run: python3 tests/test_upgrades.py
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import tomllib

import pin_language  # noqa: E402,F401  the interface in English
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import testdb  # noqa: E402
from wft import config as config_mod  # noqa: E402
from wft import trading  # noqa: E402
from wft.data import db as dbq  # noqa: E402
from wft.market import upgrades as market_upgrades  # noqa: E402
from wft.upgrades import catalogue, holdings, lists, worth  # noqa: E402

problems: list[str] = []


def check(ok, text):
    if not ok:
        problems.append(text)


# --- catalogue ---------------------------------------------------------------

def mod(path, name, limit=10, **more):
    return {"uniqueName": f"/Lotus/Upgrades/{path}", "name": name,
            "fusionLimit": limit, "type": "WARFRAME", "rarity": "COMMON", **more}


def arcane(path, name, steps, **more):
    return {"uniqueName": f"/Lotus/Upgrades/CosmeticEnhancers/{path}", "name": name,
            "levelStats": [{}] * steps, **more}


MODS = [
    mod("Mods/Warframe/AvatarHealthMaxMod", "Vitality"),
    mod("Mods/Warframe/Beginner/AvatarHealthMaxModBeginner", "Vitality", 3),
    mod("Mods/Warframe/Intermediate/AvatarHealthMaxModIntermediate", "Vitality", 5),
    mod("Mods/Immortal/Oull", "Oull", 0),
    mod("Mods/Randomized/RawRifleRandomMod", "Rifle Riven Mod", 8),
    mod("Mods/Antiques/VoidSlingEfficiency", "Operator Thing", 5),
    mod("PvPMods/Warframe/Thing", "Conclave Thing", 3),
    mod("Mods/Rifle/Beginner/OnlyFlawed", "Lone Flawed", 3),
    mod("Mods/Hidden", "Hidden Thing", 5, excludeFromCodex=True),
    mod("Mods/A/SameName", "Twin"),
    mod("Mods/B/SameName", "Twin"),
    mod("Mods/Warframe/Flow", "Flow", 5),
    mod("Mods/Warframe/Beginner/FlowBeginner", "Flow", 3),
    mod("Mods/Rifle/Serration", "Serration", 10),
    mod("Mods/Rifle/Intermediate/SerrationIntermediate", "Serration", 5),
    mod("Mods/Rifle/Expert/SerrationExpert", "Serration", 10),
    mod("Mods/Rifle/Expert/PrimedChamber", "Primed Chamber", 5),
]
ARCANES = [
    arcane("Offensive/Five", "Arcane Five", 6),
    arcane("Offensive/Three", "Exodia Three", 4),
    arcane("Utility/None", "Arcane Steadfast", 0),
    {"uniqueName": "/Lotus/Types/Game/Projections/Relic", "name": "Lith A1 Relic",
     "relicRewards": [{}]},
]

rows = catalogue.rows_from_export(MODS, ARCANES)
by_name = {r.unique_name.rsplit("/", 1)[-1]: r for r in rows}


def expect(key, kind, max_rank, special):
    row = by_name.get(key)
    got = row and (row.kind, row.max_rank, row.special)
    check(got == (kind, max_rank, special), f"{key}: {got}, expected {(kind, max_rank, special)}")


expect("AvatarHealthMaxMod", "mod", 10, None)
expect("AvatarHealthMaxModIntermediate", "mod", 5, "variant")
expect("AvatarHealthMaxModBeginner", "mod", 3, "flawed")
expect("SerrationIntermediate", "mod", 5, "variant")
expect("SerrationExpert", "mod", 10, "variant")
expect("Serration", "mod", 10, None)
expect("PrimedChamber", "mod", 5, None)
expect("Oull", "mod", 0, "requiem")
expect("RawRifleRandomMod", "mod", 8, "riven")
expect("VoidSlingEfficiency", "mod", 5, "operator")
expect("Thing", "mod", 3, "conclave")
expect("OnlyFlawed", "mod", 3, "flawed")
expect("Hidden", "mod", 5, "hidden")
expect("Five", "arcane", 5, None)
expect("Three", "arcane", 3, None)
expect("None", "arcane", 0, "hidden")
check(len(rows) == len(MODS) + 3, f"a relic became a row: {len(rows)} rows")
check(by_name["AvatarHealthMaxMod"].mod_type == "WARFRAME"
      and by_name["AvatarHealthMaxMod"].rarity == "COMMON"
      and by_name["Five"].mod_type is None, "type and rarity are not carried over")
check(all(r.special in (None, *catalogue.SPECIALS) and r.kind in catalogue.KINDS
          for r in rows), "a kind or special outside the listed ones")

home = pathlib.Path(tempfile.mkdtemp())
conn = dbq.connect(home / "warframe.sqlite")
first = catalogue.store(conn, rows)
second = catalogue.store(conn, rows)
check(first == second == len(rows), f"store twice: {first} then {second}")
check(catalogue.get(conn, by_name["Five"].unique_name)["max_rank"] == 5
      and catalogue.get(conn, "/Lotus/Nothing") is None, "get")
check(len(catalogue.all_of(conn, "arcane")) == 3
      and len(catalogue.all_of(conn, "arcane", collectable_only=True)) == 2,
      "all_of does not tell kinds or collectables apart")


def shown(key):
    return catalogue.display_name(conn, by_name[key].unique_name)


check(shown("AvatarHealthMaxMod") == "Vitality"
      and shown("AvatarHealthMaxModIntermediate") == "Vitality (variant)"
      and shown("AvatarHealthMaxModBeginner") == "Vitality (flawed)",
      f"Vitality: {shown('AvatarHealthMaxMod')}, {shown('AvatarHealthMaxModIntermediate')}, "
      f"{shown('AvatarHealthMaxModBeginner')}")
check(shown("Flow") == "Flow" and shown("FlowBeginner") == "Flow (flawed)",
      f"the only collectable of a name: {shown('Flow')}, {shown('FlowBeginner')}")
twins = [catalogue.display_name(conn, r.unique_name) for r in rows if r.name == "Twin"]
check(len(set(twins)) == 2, f"two collectables of one name look alike: {twins}")
check(shown("Oull") == "Oull", "a name of its own got a suffix")
conn.close()
shutil.rmtree(home)


# --- further sources ---------------------------------------------------------

railjack = catalogue.rows_from_export(
    MODS, ARCANES, [{"uniqueName": "/Lotus/Upgrades/Mods/Railjack/Strike",
                     "name": "Hyperstrike", "fusionLimit": 5,
                     "rarity": "RARE"}])
strike = [r for r in railjack if r.name == "Hyperstrike"]
check(len(railjack) == len(rows) + 1
      and [(r.kind, r.max_rank, r.mod_type, r.special, r.origin) for r in strike]
      == [("mod", 5, "RAILJACK", None, "export")], f"railjack: {strike}")

# The shipped file, which may be empty.
with catalogue.CURATED_FILE.open("rb") as handle:
    for entry in tomllib.load(handle).get("upgrade", []):
        check(isinstance(entry.get("name"), str) and entry["name"].strip()
              and entry.get("kind") in catalogue.KINDS
              and type(entry.get("max_rank")) is int and entry["max_rank"] >= 0,
              f"a curated entry lacks a field: {entry}")

# What follows reads a curated file of its own.
shipped_file = catalogue.CURATED_FILE
curated_folder = pathlib.Path(tempfile.mkdtemp())
catalogue.CURATED_FILE = curated_folder / "upgrades.toml"
check(catalogue.curated_rows() == [], "rows without a curated file")
catalogue.CURATED_FILE.write_text("".join(
    f'[[upgrade]]\nname = "{name}"\nkind = "{kind}"\nmax_rank = 5\n'
    for name, kind in (("Zid-An Haras", "arcane"), ("Zid-An Sek-Eel", "arcane"),
                       ("Metamorphic Magazine", "mod"))))
curated = {r.name: r for r in catalogue.curated_rows()}
check(len(curated) == 3
      and curated["Zid-An Sek-Eel"].unique_name == "/Curated/Upgrades/ZidAnSekEel"
      and all(r.origin == "curated" and r.special is None and r.max_rank == 5
              for r in curated.values()),
      f"the curated rows: {sorted(curated)}")


def listing(ref, name, max_rank, *tags):
    return {"gameRef": ref, "slug": name.lower().replace(" ", "_"),
            "maxRank": max_rank, "tags": list(tags),
            "i18n": {"en": {"name": name}}}


def _check_market_only() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    db = dbq.connect(folder / "warframe.sqlite")
    flawed = catalogue.Upgrade("/Lotus/Upgrades/Mods/Warframe/Beginner/Slide",
                               "Maglev", "mod", 3, "WARFRAME", None, "flawed")
    catalogue.store(db, [flawed])
    slide = "/Lotus/Upgrades/Mods/Warframe/AvatarSlideBoostMod"
    listed = [
        listing(slide, "Maglev", 5, "mod"),
        listing("/Lotus/Arc", "Some Arcane", 5, "arcane_enhancement"),
        listing("/Lotus/R", "Some Riven", 8, "mod", "riven"),
        listing("/Lotus/L", "Some Locator", 0, "mod", "locator"),
        listing("/Lotus/H", "Arcane Some Helmet", 0, "arcane_helmet", "skin"),
        listing("", "Some Augment Mod", 0, "mod"),
        listing("/Lotus/N", "", 3, "mod"),
        {"gameRef": "/Lotus/M", "slug": "m", "tags": ["mod"], "name": "No Ranks"},
    ]
    for _ in range(2):
        check(market_upgrades.keep_listed(db, listed) == 2, "keep_listed count")
    db.commit()
    found = {tuple(r) for r in db.execute(
        "SELECT name, kind, max_rank, special, origin FROM upgrades")}
    check(found == {("Maglev", "mod", 3, "flawed", "export"),
                    ("Maglev", "mod", 5, None, "market"),
                    ("Some Arcane", "arcane", 5, None, "market")},
          f"from the market list: {found}")
    shown = (catalogue.display_name(db, slide),
             catalogue.display_name(db, flawed.unique_name))
    check(shown == ("Maglev", "Maglev (flawed)"), f"two Maglevs: {shown}")

    catalogue.store(db, [flawed])
    check(catalogue.get(db, slide)["origin"] == "market",
          "a data update dropped a row of the market list")
    catalogue.store(db, [flawed, catalogue.Upgrade(
        slide, "Maglev", "mod", 5, "WARFRAME", None, None)])
    check(catalogue.get(db, slide)["origin"] == "export",
          "the export did not replace the market's row")
    db.close()
    shutil.rmtree(folder)


_check_market_only()


def _check_curated_gives_way() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    db = dbq.connect(folder / "warframe.sqlite")
    own = catalogue.curated_rows()
    curated_of = {r.name: r.unique_name for r in own}
    old_mod = curated_of["Metamorphic Magazine"]
    old_arcane = curated_of["Zid-An Haras"]
    # A special thing of the name does not count.
    special = catalogue.Upgrade("/Lotus/Special", "Metamorphic Magazine", "mod",
                                3, None, None, "flawed")
    catalogue.store(db, [special] + own)
    db.commit()
    check(catalogue.get(db, old_mod) is not None, "gave way to a special")

    holdings.set_count(db, old_mod, 1, 4)
    journal = holdings.write_reading(
        db, "mod", {(old_mod, 5): 2, (old_mod, 1): 1}, complete=False,
        source="file")
    holdings.set_count(db, old_arcane, 5, 1)

    # The export catches up, with fewer ranks than guessed here.
    real = catalogue.Upgrade("/Lotus/Real", "Metamorphic Magazine", "mod", 3,
                             None, None, None)
    catalogue.store(db, [special, real] + own)
    db.commit()
    check(catalogue.get(db, old_mod) is None
          and catalogue.get(db, old_arcane) is not None, "which row gave way")
    check(holdings.held(db, "/Lotus/Real") == {1: 1, holdings.UNKNOWN_RANK: 2}
          and not holdings.held(db, old_mod), 
          f"moved: {holdings.held(db, '/Lotus/Real')}")
    left = {r[0] for r in db.execute(
        "SELECT unique_name FROM upgrade_observations")}
    check(left == {"/Lotus/Real"}, f"the journal stayed behind: {left}")
    check(dbq.undo_import(db, journal) == 2
          and holdings.held(db, "/Lotus/Real") == {1: 4},
          f"undo after the move: {holdings.held(db, '/Lotus/Real')}")

    # The market list catches up with an arcane.
    market_upgrades.keep_listed(
        db, [listing("/Lotus/Haras", "Zid-an Haras", 5, "arcane_enhancement")])
    db.commit()
    check(catalogue.get(db, old_arcane) is None
          and holdings.held(db, "/Lotus/Haras") == {5: 1}, "market catches up")
    catalogue.store(db, [special, real] + own)
    check(catalogue.get(db, old_arcane) is None
          and catalogue.get(db, old_mod) is None, "a curated row came back")
    db.close()
    shutil.rmtree(folder)


_check_curated_gives_way()


def _check_column_added() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    path = folder / "warframe.sqlite"
    db = dbq.connect(path)
    db.execute("ALTER TABLE upgrades DROP COLUMN origin")
    db.execute("INSERT INTO upgrades(unique_name, name, kind, max_rank) "
               "VALUES('/Lotus/X', 'X', 'mod', 1)")
    db.commit()
    db.close()
    db = dbq.connect(path)
    check(catalogue.get(db, "/Lotus/X")["origin"] == "export",
          "a table without origin did not get the column")
    db.close()
    shutil.rmtree(folder)


_check_column_added()


# --- ensure ------------------------------------------------------------------

class _Cfg:
    def __init__(self, folder):
        self.manifest_dir = folder
        self.db_path = folder / "warframe.sqlite"


def _check_ensure() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    cfg = _Cfg(folder)
    catalogue.ensure_at_start(cfg)
    check(not cfg.db_path.exists(), "ensure_at_start created a database")
    db = dbq.connect(cfg.db_path)
    check(catalogue.ensure(cfg, db) == 0, "ensure without manifests")
    (folder / "ExportUpgrades_en.json").write_text(
        json.dumps({"ExportUpgrades": MODS}))
    check(catalogue.ensure(cfg, db) == 0, "ensure with one manifest of two")
    (folder / "ExportRelicArcane_en.json").write_text("not json")
    check(catalogue.ensure(cfg, db) == 0, "ensure with a broken manifest")
    catalogue.ensure_at_start(cfg)
    (folder / "ExportRelicArcane_en.json").write_text(
        json.dumps({"ExportRelicArcane": ARCANES}))
    catalogue.ensure_at_start(cfg)
    own = [r.kind for r in catalogue.curated_rows()]
    check(len(catalogue.all_of(db, "mod")) == len(MODS) + own.count("mod")
          and len(catalogue.all_of(db, "arcane")) == 3 + own.count("arcane"),
          "ensure did not fill")
    check(catalogue.ensure(cfg, db) == 0, "ensure filled a filled table")
    db.close()
    shutil.rmtree(folder)


_check_ensure()


catalogue.CURATED_FILE = shipped_file
shutil.rmtree(curated_folder)


# --- holdings ----------------------------------------------------------------

def refused(call, *args, **kwargs):
    try:
        call(*args, **kwargs)
    except ValueError:
        return True
    return False


def _check_holdings() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    db = dbq.connect(folder / "warframe.sqlite")
    catalogue.store(db, rows)
    db.commit()
    vit = by_name["AvatarHealthMaxMod"].unique_name
    ser = by_name["Serration"].unique_name
    oull = by_name["Oull"].unique_name
    five = by_name["Five"].unique_name
    unknown = holdings.UNKNOWN_RANK

    for args in (("/Lotus/Nothing", 0, 1), (vit, 11, 1), (vit, -2, 1),
                 (vit, 0, -1), ("/Lotus/Nothing", 0, 0)):
        check(refused(holdings.set_count, db, *args), f"set_count took {args[1:]}")
    holdings.set_count(db, vit, 10, 1)
    holdings.set_count(db, vit, unknown, 2)
    holdings.set_count(db, vit, 0, 5)
    holdings.set_count(db, vit, 0, 3)
    check(holdings.held(db, vit) == {-1: 2, 0: 3, 10: 1},
          f"held: {holdings.held(db, vit)}")
    holdings.set_count(db, vit, unknown, 0)
    holdings.set_count(db, five, 5, 1)
    holdings.set_count(db, oull, 0, 4)
    check(holdings.all_held(db, "mod") == {vit: {0: 3, 10: 1}, oull: {0: 4}}
          and holdings.all_held(db, "arcane") == {five: {5: 1}}, "all_held")
    total = holdings.totals(db, "mod")
    check((total.owned, total.copies, total.read_at) == (1, 8, None)
          and total.collectable == len(catalogue.all_of(db, "mod", True)),
          f"totals: {total}")

    check(refused(holdings.give_away, db, vit, 0, 4)
          and refused(holdings.give_away, db, vit, 5)
          and refused(holdings.give_away, db, vit, 0, 0)
          and holdings.held(db, vit) == {0: 3, 10: 1}, "give_away below 0")
    check(holdings.give_away(db, vit, 0) == 2
          and holdings.give_away(db, vit, 0, 2) == 0
          and holdings.held(db, vit) == {10: 1}, "give_away")

    # One count at one rank in place of all that was held (charges).
    holdings.set_count(db, vit, 3, 2)
    holdings.set_only(db, vit, 0, 4)
    check(holdings.held(db, vit) == {0: 4}, "set_only keeps other ranks")
    check(refused(holdings.set_only, db, vit, 99, 1)
          and holdings.held(db, vit) == {0: 4}, "set_only wrote a refused rank")
    holdings.set_only(db, vit, 0, 0)
    check(holdings.held(db, vit) == {}, "set_only with 0 left a row")
    holdings.set_count(db, vit, 10, 1)

    # A complete reading replaces its kind; an incomplete one only adds.
    holdings.set_count(db, vit, 0, 3, "before")
    part_date = trading.data_age(db).stock_changed
    journal = holdings.write_reading(
        db, "mod", {(vit, 0): 7, (ser, 10): 2}, complete=False, source="file")
    check(holdings.held(db, vit) == {0: 7, 10: 1}
          and holdings.held(db, oull) == {0: 4}, "an incomplete reading zeroed")
    check(trading.data_age(db).stock_changed == part_date,
          "a reading of mods dated the stock of parts")
    check(holdings.totals(db, "mod").read_at is not None
          and holdings.totals(db, "arcane").read_at is None, "read_at")
    whole = holdings.write_reading(
        db, "mod", {(ser, 10): 5}, complete=True, source="video", note="all")
    check(holdings.all_held(db, "mod") == {ser: {10: 5}}
          and holdings.held(db, five) == {5: 1},
          f"a complete reading: {holdings.all_held(db, 'mod')}")

    # A reading can carry the time it was taken; one taken back counts no more.
    written = holdings.totals(db, "arcane").read_at
    check(written is None, "read_at of a kind never read")
    newest = holdings.totals(db, "mod").read_at
    for given, stored in (("2001-02-03T12:06:04Z", "2001-02-03 12:06:04"),
                          ("2001-02-03 12:06:04", "2001-02-03 12:06:04"),
                          ("2001-02-03T13:06:04+01:00", "2001-02-03 12:06:04")):
        reading = holdings.write_reading(db, "arcane", {(five, 5): 1},
                                         complete=False, source="file",
                                         read_at=given)
        check(holdings.totals(db, "arcane").read_at == stored,
              f"read_at {given}: {holdings.totals(db, 'arcane').read_at}")
        dbq.undo_import(db, reading)
        check(holdings.totals(db, "arcane").read_at is None,
              "an undone reading dates the page")
        db.execute("DELETE FROM imports WHERE id = ?", (reading,))
        db.execute("DELETE FROM upgrade_observations WHERE import_id = ?",
                   (reading,))
    early, late = (holdings.write_reading(
        db, "arcane", {(five, 5): 1}, complete=False, source="file",
        read_at=when) for when in ("2002-01-01T00:00:00Z", "2001-01-01T00:00:00Z"))
    check(holdings.totals(db, "arcane").read_at == "2002-01-01 00:00:00",
          "the newest reading is not the one taken last")
    dbq.undo_import(db, early)
    check(holdings.totals(db, "arcane").read_at == "2001-01-01 00:00:00",
          "read_at after taking the newest back")
    for reading in (early, late):
        db.execute("DELETE FROM imports WHERE id = ?", (reading,))
        db.execute("DELETE FROM upgrade_observations WHERE import_id = ?",
                   (reading,))
    db.commit()
    check(holdings.totals(db, "mod").read_at == newest, "read_at of mods moved")
    count = len(dbq.recent_imports(db))
    for wrong in ("", "yesterday", "2001-02-03", "2001-13-03T12:00:00Z", 5):
        check(refused(holdings.write_reading, db, "arcane", {(five, 5): 1},
                      complete=False, source="file", read_at=wrong),
              f"write_reading took the time {wrong!r}")
    check(len(dbq.recent_imports(db)) == count, "a refused time wrote")

    listed = {row["id"]: row for row in dbq.recent_imports(db)}
    check((listed[whole]["kind"], listed[whole]["rows"], listed[whole]["changed"],
           listed[whole]["note"]) == ("upgrades", 4, 4, "all"),
          f"the journal: {dict(listed[whole])}")
    shown_rows = dbq.import_rows(db, whole)
    check({(r["kind"], r["unique_name"], r["rank"], r["before"], r["after"])
           for r in shown_rows} == {("mod", ser, 10, 2, 5), ("mod", vit, 0, 7, 0),
                                    ("mod", vit, 10, 1, 0), ("mod", oull, 0, 4, 0)},
          "import_rows of a reading")
    check(dbq.name_for(db, "mod", vit) == "Vitality", "name_for a mod")

    # Taking it back leaves what was changed since.
    holdings.set_count(db, vit, 0, 9)
    left: dict = {}
    check(dbq.undo_preview(db, whole, left) == 3 and left["changed"] == 1,
          f"undo_preview: {left}")
    check(holdings.all_held(db, "mod") == {vit: {0: 9}, ser: {10: 5}},
          "undo_preview wrote")
    left = {}
    check(dbq.undo_import(db, whole, left) == 3 and left["changed"] == 1,
          f"undo_import: {left}")
    check(holdings.all_held(db, "mod")
          == {vit: {0: 9, 10: 1}, ser: {10: 2}, oull: {0: 4}},
          f"after undo: {holdings.all_held(db, 'mod')}")
    check(dbq.undo_import(db, whole) == 0, "taken back twice")
    check(dbq.undo_import(db, journal) == 1
          and holdings.all_held(db, "mod") == {vit: {0: 9, 10: 1}, oull: {0: 4}},
          f"the incomplete one: {holdings.all_held(db, 'mod')}")
    check(db.execute("SELECT source FROM owned_upgrades WHERE unique_name = ? "
                     "AND rank = 10", (vit,)).fetchone()[0] == "manual",
          "the source did not come back")

    # A refused row writes nothing at all.
    count = len(dbq.recent_imports(db))
    for kind, wrong in (("mod", {(ser, 10): 1, (ser, 11): 1}),
                        ("mod", {(ser, 10): 1, (five, 0): 1}),
                        ("relic", {})):
        check(refused(holdings.write_reading, db, kind, wrong, complete=True,
                      source="file"), f"write_reading took {kind} {wrong}")
    check(len(dbq.recent_imports(db)) == count
          and holdings.all_held(db, "mod") == {vit: {0: 9, 10: 1}, oull: {0: 4}},
          "a refused reading wrote")

    removed = dbq.delete_holdings(db)
    check(removed["owned_upgrades"] == 4 and removed["upgrade_observations"] == 6
          and removed["imports"] == 2 and not holdings.all_held(db, "mod")
          and not holdings.all_held(db, "arcane"), f"delete_holdings: {removed}")
    db.close()
    shutil.rmtree(folder)


_check_holdings()


# --- worth and lists ---------------------------------------------------------

class _Settings:
    def __init__(self, **trading_keys):
        self.values = {f"trading.{k}": v for k, v in trading_keys.items()}

    def get(self, key, default=None):
        return self.values.get(key, default)


def price(rank0=None, rank0_count=9, top=None, top_count=9):
    return {"rank0_min": rank0, "rank0_count": 0 if rank0 is None else rank0_count,
            "max_min": top, "max_count": 0 if top is None else top_count}


def _check_settings() -> None:
    plain = [1, 3, 6, 10, 15, 21]
    shipped = tomllib.loads((pathlib.Path(__file__).resolve().parent.parent
                             / "config.example.toml").read_text())["trading"]
    check((shipped["arcane_copies_per_rank"], shipped["upgrade_min_platinum"],
           shipped["upgrade_thin_offers"],
           shipped["arcane_single_floor_platinum"]) == (plain, 5, 2, 1),
          "the shipped settings differ from the defaults")
    for wrong in (None, "1,3", 7, [], [1, 3, 6, 10, 15], [1, 3, 3, 10, 15, 21],
                  [0, 3, 6, 10, 15, 21], [21, 15, 10, 6, 3, 1],
                  [1, 3, 6, 10, 15, 21.5], [True, 3, 6, 10, 15, 21]):
        got = worth.ladder(_Settings(arcane_copies_per_rank=wrong))
        check(got == plain, f"ladder took {wrong!r}: {got}")
    check(worth.ladder(None) == plain and worth.ladder(
        _Settings(arcane_copies_per_rank=[1, 2, 3, 4, 5, 6])) == [1, 2, 3, 4, 5, 6],
        "a ladder of one's own")
    for read, key, default in (
            (worth.min_platinum, "upgrade_min_platinum", 5),
            (worth.thin_offers, "upgrade_thin_offers", 2),
            (worth.single_floor, "arcane_single_floor_platinum", 1)):
        for wrong in (-1, "7", True, float("inf"), float("nan"), [7]):
            check(read(_Settings(**{key: wrong})) == default,
                  f"{key} took {wrong!r}")
        check(read(None) == default and read(_Settings(**{key: 0})) == 0
              and read(_Settings(**{key: 7})) == 7, key)


def _check_worth() -> None:
    steps = worth.ladder(None)
    for held, spare in (({10: 1, 0: 3}, {0: 3}), ({5: 2, 0: 1}, {5: 1, 0: 1}),
                        ({-1: 2}, {-1: 1}), ({3: 1}, {}), ({}, {})):
        check(worth.spare_mods(held) == spare,
              f"spare_mods {held}: {worth.spare_mods(held)}")

    got = worth.mod_worth({5: 1, 0: 1}, 5, price(4, top=38), None)
    check(got == (42, False, ((1, "Max rank", 38), (1, "Rank 0", 4))),
          f"mod_worth: {got}")
    got = worth.mod_worth({3: 1, -1: 1}, 5, price(4, top=38), None)
    check(got == (8, False, ((2, "Rank 0", 4),)), f"a rank between: {got}")
    got = worth.mod_worth({0: 1}, 5, price(12, rank0_count=2), None)
    check((got.platinum, got.thin) == (12, True), f"thin: {got}")
    check(not worth.mod_worth({0: 1}, 5, price(12, rank0_count=3), None).thin,
          "3 offers are thin")
    for nothing in (None, price(), {"rank0_min": None, "rank0_count": None,
                                    "max_min": None, "max_count": None},
                    {"rank0_min": 3, "rank0_count": 0, "max_min": None,
                     "max_count": 0}):
        check(worth.mod_worth({0: 2}, 5, nothing, None).platinum is None,
              f"a value without a price: {nothing}")
    check(worth.mod_worth({0: 1}, 0, price(3), None).parts
          == ((1, "Rank 0", 3),), "a mod without ranks")

    held = {5: 1, 0: 31}
    check(worth.arcane_copies(held, steps) == 52
          and worth.arcane_spare(held, 5, steps) == 31
          and worth.arcane_spare_cards(held, 5, steps) == {0: 31}
          and worth.arcane_missing(held, 5, steps) == 0, "52 copies")
    got = worth.arcane_worth(31, 5, price(3, top=95), None)
    check(got == (125, False, ((1, "Max rank", 95), (10, "Rank 0", 3))),
          f"arcane_worth 31: {got}")
    check(worth.arcane_worth(21, 5, price(3), None).platinum is None
          and worth.arcane_worth(31, 5, price(3), None).platinum is None,
          "a full stack valued at the unranked price")
    check(worth.arcane_worth(31, 5, price(top=95), None).platinum == 95,
          "a rest without a price")
    check(worth.arcane_worth(4, 5, price(top=95), None).platinum is None,
          "a rest alone without a price")
    check(worth.arcane_worth(1, 5, price(1), None).platinum is None
          and worth.arcane_worth(1, 5, price(2), None).platinum == 2
          and worth.arcane_worth(2, 5, price(1), None).platinum == 2,
          "the floor of a single copy")
    check(worth.arcane_worth(4, 5, price(7), None).platinum == 28, "4 x 7")
    got = worth.arcane_worth(31, 5, price(3, top=95, top_count=1), None)
    check(got.thin and got.platinum == 125, f"a thin stack price: {got}")
    for held, top, cards, units in (
            ({5: 2}, 5, {5: 1}, 21), ({5: 2, 0: 3}, 5, {0: 3, 5: 1}, 24),
            ({0: 52}, 5, {0: 31}, 31), ({5: 1, 3: 1}, 5, {3: 1}, 10),
            ({3: 3}, 5, {}, 0), ({4: 1, 0: 10}, 5, {0: 4}, 4),
            ({2: 3, 5: 1}, 5, {2: 3}, 18), ({0: 20}, 5, {}, 0),
            ({3: 1, 0: 2}, 3, {0: 2}, 2), ({-1: 2, 0: 2, 5: 1}, 5,
                                           {-1: 2, 0: 2}, 4),
            ({}, 5, {}, 0)):
        got = (worth.arcane_spare_cards(held, top, steps),
               worth.arcane_spare(held, top, steps))
        check(got == (cards, units), f"spare cards of {held}: {got}")

    check(worth.arcane_missing({}, 3, steps) == 10
          and worth.arcane_spare({3: 1}, 3, steps) == 0, "rank 3 takes 10")
    check(worth.arcane_worth(10, 5, price(3, top=95), None).platinum == 30
          and worth.arcane_worth(31, 5, price(3, top=95), None).platinum == 125,
          "the worth of spare cards")
    check(worth.arcane_copies({1: 1, 0: 2}, steps) == 5
          and worth.arcane_missing({1: 1, 0: 2}, 5, steps) == 16, "16 missing")
    check(worth.arcane_copies({-1: 3}, steps) == 3, "unknown ranks")


def _check_lists() -> None:
    folder = pathlib.Path(tempfile.mkdtemp())
    db = dbq.connect(folder / "warframe.sqlite")
    catalogue.store(db, rows)
    name = lambda key: by_name[key].unique_name
    vit, ser, five, three = (name("AvatarHealthMaxMod"), name("Serration"),
                             name("Five"), name("Three"))
    flow, chamber = name("Flow"), name("PrimedChamber")
    conclave, operator = name("Thing"), name("VoidSlingEfficiency")
    listings = {vit: ("vitality", 10, price(4, top=38)),
                ser: ("serration", 10, price(1, top=50)),
                flow: ("flow", 5, price(12, rank0_count=2)),
                chamber: ("chamber", 5, None),
                five: ("five", 5, price(3, top=95)),
                three: ("three", 3, price(7)),
                operator: ("operator", 5, price(9)),
                conclave: ("conclave", 3, price(9))}
    for unique, (slug, top, found) in listings.items():
        db.execute("INSERT INTO market_upgrades(unique_name, slug, kind, max_rank) "
                   "VALUES(?,?,?,?)", (unique, slug,
                                       catalogue.get(db, unique)["kind"], top))
        if found:
            db.execute(
                "INSERT INTO upgrade_prices(slug, rank0_min, rank0_count, "
                "max_min, max_count, fetched_at) VALUES(?,?,?,?,?,?)",
                (slug, found["rank0_min"], found["rank0_count"],
                 found["max_min"], found["max_count"], "2026-01-02 10:00:00"))
        else:                       # asked, and the request failed
            db.execute("INSERT INTO upgrade_prices(slug, state) "
                       "VALUES(?, 'error')", (slug,))
    db.commit()
    for unique, rank, count in ((vit, 10, 1), (vit, 0, 3), (ser, 10, 1),
                                (ser, 0, 4), (flow, 0, 2), (five, 5, 1),
                                (five, 0, 31), (three, 0, 4),
                                (conclave, 0, 3), (operator, -1, 3)):
        holdings.set_count(db, unique, rank, count)
    stored = db.total_changes

    everything = {r.unique_name: r for r in lists.collection_rows(db, "mod")}
    check(everything.keys() == {r["unique_name"]
                                for r in catalogue.all_of(db, "mod")
                                if r["special"] in catalogue.ALWAYS_SHOWN},
          "collection")
    check(len({r.name for r in everything.values()}) == len(everything),
          "2 rows that cannot be told apart")
    row = everything[operator]
    check(row.held and row.spare == {} and row.worth is None
          and row.missing == 0, f"a special without a trade: {row}")
    # A Conclave mod is traded: all but one copy is spare, and it never lacks.
    row = everything[conclave]
    check(row.spare == {0: 2} and row.worth.platinum == 18 and row.missing == 0,
          f"a Conclave mod: {row}")
    check(everything[conclave].price is not None
          and everything[operator].price is not None, "prices of specials")
    check(everything[chamber].missing == 1
          and everything[name("Oull")].missing == 0, "missing mods")
    both = everything[vit].price
    check(worth.quote(both, False, None) == (4, 9, False)
          and worth.quote(both, True, None) == (38, 9, False), "both prices")
    check(worth.quote(everything[flow].price, False, None) == (12, 2, True)
          and worth.quote(everything[flow].price, True, None)
          == (None, 0, False), "a thin and a missing price")
    check(worth.quote(everything[chamber].price, False, None).platinum is None,
          "a row without a price")
    collected = {r.unique_name: r for r in lists.collection_rows(db, "arcane")}
    check(collected[five].spare == {0: 31} and collected[five].missing == 0
          and collected[three].missing == 6 and collected[three].spare == {},
          "collection of arcanes")

    offered = {r.unique_name: r for r in lists.offer_rows(db, "mod", None)}
    check(offered.keys() == {vit, ser, flow, conclave},
          f"offer: {sorted(offered)}")
    check(offered[vit].spare == {0: 3} and offered[vit].worth.platinum == 12,
          f"vitality: {offered[vit]}")
    kept, cheap = lists.split_cheap(list(offered.values()), None)
    check({r.unique_name for r in kept} == {flow, conclave} and cheap == 7,
          f"split_cheap: {[r.name for r in kept]} {cheap}")
    for limit, copies in ((4, 4), (5, 7), (0, 0), (2, 4), (1, 0)):
        got = lists.split_cheap(list(offered.values()),
                                _Settings(upgrade_min_platinum=limit))[1]
        check(got == copies, f"split_cheap at {limit}: {got}")

    # Per copy: the maxed one stays, the unranked one is only counted.
    mixed = offered[vit]._replace(spare={10: 1, 0: 1}, worth=worth.mod_worth(
        {10: 1, 0: 1}, 10, offered[vit].price, None))
    listed_rows, cheap_copies = lists.split_cheap([mixed], None)
    check([(r.spare, r.worth.platinum) for r in listed_rows] == [({10: 1}, 38)]
          and cheap_copies == 1, f"a mixed row: {listed_rows} {cheap_copies}")
    check(mixed.spare == {10: 1, 0: 1}, "split_cheap changed its input")

    check(lists.total(list(offered.values())) == 34, "a thin row in the sum")
    kept = lists.split_cheap(list(offered.values()),
                             _Settings(upgrade_min_platinum=2))[0]
    text = lists.message(kept, "mod", "offer",
                         _Settings(upgrade_min_platinum=2), 4,
                         as_of=dt.date(2026, 1, 3), tz=dt.timezone.utc)
    check(text == (
        "**Mods I can give away** (as of 2026-01-03)\n"
        "Platinum per copy in brackets: the cheapest seller on warframe.market, "
        "checked 2026-01-02.\n\n"
        "- Conclave Thing: 2x R0 (9p)\n- Flow: R0\n- Vitality: 3x R0 (4p)\n\n"
        "4 more copies under 2p.\n"), f"message of mods: {text!r}")

    arcanes = lists.offer_rows(db, "arcane", None)
    check([(r.unique_name, r.spare) for r in arcanes] == [(five, {0: 31})],
          f"offer of arcanes: {arcanes}")
    text = lists.message(arcanes, "arcane", "offer", None,
                         as_of=dt.date(2026, 1, 3), tz=dt.timezone.utc)
    check("- Arcane Five: 31x R0 (1 full stack 95p + 10x 3p)\n" in text
          and "more under" not in text, f"message of arcanes: {text!r}")
    db.execute("UPDATE upgrade_prices SET max_count = 1 WHERE slug = 'five'")
    thin = lists.offer_rows(db, "arcane", None)
    text = lists.message(thin, "arcane", "offer", None, as_of=dt.date(2026, 1, 3))
    check(lists.total(thin) == 0 and text.endswith("- Arcane Five: 31x R0\n")
          and "Platinum" not in text, f"a thin stack price: {text!r}")

    wanted = lists.want_rows(db, "mod", None)
    check([r.unique_name for r in wanted] == [chamber], f"want: {wanted}")
    check(lists.want_rows(db, "arcane", None)[0][:1] == (three,)
          and lists.want_rows(db, "arcane", None)[0].missing == 6, "want arcanes")
    text = lists.message(lists.want_rows(db, "arcane", None), "arcane", "want",
                         None, as_of=dt.date(2026, 1, 3))
    check("- Exodia Three: 6x (7p)" in text, f"want message: {text!r}")
    check(lists.split_cheap(arcanes, _Settings(upgrade_min_platinum=126))
          == ([], 31) and lists.split_cheap(arcanes, None) == (arcanes, 0),
          "cheap arcanes are counted in cards")
    check(refused(lists.message, [], "mod", "sell", None), "an unknown side")
    check(db.total_changes == stored + 1, "the lists wrote")   # the UPDATE above

    # A thing that has turned out to be a special keeps no price.
    db.execute("UPDATE upgrades SET special = 'variant' WHERE unique_name = ?",
               (vit,))
    again = {r.unique_name: r for r in lists.collection_rows(db, "mod")}
    check(again[vit].price is None and not again[vit].spare, "a variant")
    db.close()
    shutil.rmtree(folder)


_check_settings()
_check_worth()
_check_lists()


def _check_what_is_listed() -> None:
    """Hidden, variant and riven things and shadows are listed once held."""
    folder = pathlib.Path(tempfile.mkdtemp())
    db = dbq.connect(folder / "warframe.sqlite")
    make = lambda key, name, special=None: catalogue.Upgrade(
        f"/T/{key}", name, "mod", 5, "WARFRAME", None, special)
    catalogue.store(db, [make("Real", "Twice"), make("Ghost", "Twice"),
                         make("Hidden", "Secret", "hidden"),
                         make("Variant", "Twice", "variant"),
                         make("Riven", "Riven Mod", "riven"),
                         make("Flawed", "Worn", "flawed")])

    def seen():
        return {r.unique_name: r.name
                for r in lists.collection_rows(db, "mod")}

    # Without a market list nothing says which of the two is the real one.
    check(seen() == {"/T/Ghost": "Twice", "/T/Real": "Twice (2)",
                     "/T/Flawed": "Worn"}, f"without a list: {seen()}")
    db.execute("INSERT INTO market_upgrades(unique_name, slug, kind, max_rank) "
               "VALUES('/T/Real', 'twice', 'mod', 5)")
    check(seen() == {"/T/Real": "Twice", "/T/Flawed": "Worn"},
          f"nothing held: {seen()}")
    check(holdings.totals(db, "mod").collectable == 1, "a shadow to collect")
    for key in ("Ghost", "Hidden", "Variant", "Riven"):
        holdings.set_count(db, f"/T/{key}", 0, 1)
    check(seen() == {"/T/Real": "Twice", "/T/Ghost": "Twice (2)",
                     "/T/Variant": "Twice (variant)", "/T/Hidden": "Secret",
                     "/T/Riven": "Riven Mod", "/T/Flawed": "Worn"},
          f"held: {seen()}")
    totals = holdings.totals(db, "mod")
    check((totals.owned, totals.collectable) == (1, 2),
          f"a held shadow counts: {totals}")
    db.close()
    shutil.rmtree(folder)


_check_what_is_listed()


# --- a database of 1.7.3 -----------------------------------------------------

def _check_old_database() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    try:
        old = subprocess.run(
            ["git", "-C", str(root), "show", "27b4809:wft/data/schema.sql"],
            capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        print("SKIPPED: the check of an old database takes its schema from git, "
              "and this is no copy with that history.")
        return
    folder = pathlib.Path(tempfile.mkdtemp())
    path = folder / "warframe.sqlite"
    before = sqlite3.connect(path)
    before.executescript(old)
    before.execute("INSERT INTO owned_relics(relic_unique, count) VALUES('r', 3)")
    before.execute("INSERT INTO imports(source) VALUES('old')")
    before.commit()
    layout = {name: sql for name, sql in before.execute(
        "SELECT name, sql FROM sqlite_master WHERE type = 'table'")}
    before.close()

    db = dbq.connect(path)
    now = {row["name"]: row["sql"] for row in db.execute(
        "SELECT name, sql FROM sqlite_master WHERE type = 'table'")}
    check({"upgrades", "owned_upgrades", "upgrade_observations",
           "upgrade_aliases"} <= now.keys(),
          "the new tables are missing in an old database")
    # The journal gains a column; 1.7.3 names the columns it writes, so it may.
    check(all(now[name] == sql for name, sql in layout.items()
              if name != "imports"), "a table of 1.7.3 changed")
    columns = [(row["name"], row["notnull"]) for row in db.execute(
        "PRAGMA table_info(imports)")]
    check(columns[-1] == ("read_at", 0)
          and db.execute("SELECT read_at FROM imports").fetchone()[0] is None,
          f"the journal of an old database: {columns}")
    check(db.execute("SELECT count FROM owned_relics").fetchone()[0] == 3
          and db.execute("SELECT source FROM imports").fetchone()[0] == "old",
          "rows of an old database are gone")
    db.close()
    shutil.rmtree(folder)


_check_old_database()


def _check_game_data() -> None:
    live = config_mod.load().manifest_dir
    needed = ("ExportUpgrades_en.json", "ExportRelicArcane_en.json",
              "ExportRecipes_en.json")
    if not all((live / name).is_file() for name in needed):
        print("SKIPPED: the catalogue check builds from the downloaded manifests, "
              "and there are none. " + testdb.HOW_TO_GET_THE_DATA)
        return
    from wft.data import build

    scratch = pathlib.Path(tempfile.mkdtemp())
    cfg = config_mod.load()
    cfg.override("paths.data_dir", str(scratch))
    shutil.copytree(live, cfg.manifest_dir, dirs_exist_ok=True)
    counts = build.build(cfg, [])
    db = dbq.connect(cfg.db_path)

    mods = catalogue.all_of(db, "mod")
    arcanes = catalogue.all_of(db, "arcane")
    check(counts["mods"] == len(mods) and counts["arcanes"] == len(arcanes),
          f"build counts {counts['mods']}/{counts['arcanes']}, "
          f"table {len(mods)}/{len(arcanes)}")
    check(len(mods) >= 1600, f"only {len(mods)} mods")
    # Measured on the manifests of 2026-12-28; an update of the game moves it,
    # so a difference is reported and does not fail.
    measured = 1222
    collectable = catalogue.all_of(db, "mod", collectable_only=True)
    found_mods = sum(r["origin"] == "export" and r["mod_type"] != "RAILJACK"
                     for r in collectable)
    print(f"    collectable mods of ExportUpgrades: {found_mods}, measured before "
          f"{measured}; with Railjack and curated ones: {len(collectable)}")
    railjack = [r for r in mods if r["mod_type"] == "RAILJACK"]
    own = sum(r["origin"] == "curated" for r in mods + arcanes)
    check(railjack, "no Railjack mods")
    print(f"    Railjack mods: {len(railjack)}, collectable "
          f"{sum(r['special'] is None for r in railjack)}; curated rows: {own}")
    check(all(0 <= r["max_rank"] <= 10 for r in mods + arcanes),
          "a maximum rank outside 0 to 10")
    ordinary = {kind: catalogue.all_of(db, kind, collectable_only=True)
                for kind in catalogue.KINDS}
    labels = collections.Counter(
        catalogue.display_name(db, r["unique_name"])
        for kind in catalogue.KINDS for r in ordinary[kind])
    twice = sorted(label for label, n in labels.items() if n > 1)
    check(not twice, f"collectables that look alike: {twice[:5]}")
    every = collections.Counter(
        catalogue.display_name(db, r["unique_name"]) for r in mods + arcanes)
    check(not any(n > 1 for n in every.values()),
          f"rows that look alike: {[x for x, n in every.items() if n > 1][:5]}")

    shared = collections.Counter(
        r["name"] for r in catalogue.all_of(db, "mod", collectable_only=True))
    print("    mod names still shared by collectables: "
          + ", ".join(sorted(name for name, n in shared.items() if n > 1)))

    # An empty table is filled from the manifests on disk, a filled one is not
    # touched.
    db.execute("DELETE FROM upgrades")
    db.commit()
    check(catalogue.ensure(cfg, db) == len(mods) + len(arcanes)
          and catalogue.ensure(cfg, db) == 0, "ensure on the manifests")

    # An update without the mod list leaves the catalogue and what is held.
    held = next(r["unique_name"] for r in mods if r["origin"] == "export")
    holdings.set_count(db, held, 0, 2)
    before = [tuple(r) for r in db.execute(
        "SELECT * FROM upgrades ORDER BY unique_name")]
    (cfg.manifest_dir / "ExportUpgrades_en.json").unlink()
    notes: list = []
    again = build.build(cfg, notes)
    after = [tuple(r) for r in db.execute(
        "SELECT * FROM upgrades ORDER BY unique_name")]
    check(after == before and again["mods"] == counts["mods"]
          and holdings.held(db, held) == {0: 2},
          f"an update without ExportUpgrades: {len(before)} rows before, "
          f"{len(after)} after, held {holdings.held(db, held)}")
    check(any("ExportUpgrades_en.json" in str(note) for note in notes),
          f"the update does not name the missing list: {notes}")

    for kind, found in (("mod", mods), ("arcane", arcanes)):
        print(f"    {kind}s: {len(found)}, collectable {len(ordinary[kind])}, special "
              f"{dict(collections.Counter(r['special'] for r in found if r['special']))}")
        names = collections.Counter(r["name"] for r in ordinary[kind])
        print(f"    {kind} names shared by collectables: "
              f"{sum(n > 1 for n in names.values())} names, "
              f"{sum(n for n in names.values() if n > 1)} rows")

    # The in-game arcane counter on 2026-12-28. Nothing in the export says which
    # entries it leaves out, so a difference is reported and does not fail.
    in_game = 179
    if len(ordinary["arcane"]) != in_game:
        folders: dict[str, list[str]] = {}
        for r in ordinary["arcane"]:
            folders.setdefault(r["unique_name"].split("/")[-2], []).append(r["name"])
        print(f"    collectable arcanes: {len(ordinary['arcane'])}, the game counted "
              f"{in_game}; candidates by folder:")
        for folder, names in sorted(folders.items()):
            print(f"      {folder} ({len(names)}): {', '.join(sorted(names))}")
    db.close()
    shutil.rmtree(scratch)


_check_game_data()

if problems:
    print("FAILED")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("upgrades: catalogue, holdings, worth and lists OK")
