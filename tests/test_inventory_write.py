#!/usr/bin/env python3
"""`wf inventory --write` (wft/data/inventory_file).

The game data comes from a copy of the reference database (`testdb`), with
every holding taken out of the copy first: what is held here is the test's own.
The command runs in a home of its own.

Run: python3 tests/test_inventory_write.py
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

import pin_language  # noqa: E402,F401  the interface in English
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import testdb  # noqa: E402
from wft import config  # noqa: E402

# Named before the folders below take the place of the configured ones.
SOURCE = testdb.source_database(config)
if not testdb.has_game_data(SOURCE):
    print(f"SKIPPED: no game data. {testdb.HOW_TO_GET_THE_DATA}")
    sys.exit(0)

home = pathlib.Path(tempfile.mkdtemp(prefix="wft-inventory-write-"))
os.environ["HOME"] = str(home)
os.environ["XDG_CONFIG_HOME"] = str(home / "config")
os.environ["XDG_DATA_HOME"] = str(home / "data")

from wft.data import db as dbq  # noqa: E402

problems: list[str] = []


def check(ok, text):
    if not ok:
        problems.append(text)


def wf(*arguments) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(ROOT / "bin" / "wf"), "inventory",
                           *arguments], capture_output=True, text=True,
                          env=dict(os.environ))


def written() -> dict:
    target = home / "inventory.json"
    done = wf("--write", str(target))
    data = json.loads(target.read_text(encoding="utf-8"))
    want = (f"Wrote {len(data['parts'])} part(s), {len(data['items'])} built "
            f"item(s) and {len(data['relics'])} relic(s) to {target}\n")
    check(done.returncode == 0 and done.stdout == want,
          f"the command: {done.stdout!r} {done.stderr}")
    check(not target.with_name(target.name + ".part").exists(),
          "the part file stayed")
    return data


path = config.load().db_path
check(home in path.parents, f"the database is not in the test's home: {path}")
if problems:
    print("FAIL:", problems[0])
    sys.exit(1)
testdb.copy_database(SOURCE, path)
conn = dbq.connect(path)
for table in ("owned_parts", "owned_items", "owned_relics", "owned_upgrades",
              "kept_items"):
    conn.execute(f"DELETE FROM {table}")
conn.commit()

TIME = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
data = written()
check((data["format"], data["version"]) == ("warframe-tracker-inventory", 1)
      and TIME.fullmatch(data["written_at"]), f"the head: {data}")
check((data["parts"], data["items"], data["relics"]) == ([], [], []),
      f"an empty database: {data}")

part = conn.execute(
    "SELECT unique_name, name, item_unique, count_needed FROM parts "
    "WHERE alias_of IS NULL AND "
    "is_blueprint = 1 AND name LIKE '% Prime Blueprint' ORDER BY name").fetchone()
built, sold = conn.execute(
    "SELECT unique_name, name, category FROM items WHERE is_prime = 1 "
    "ORDER BY unique_name LIMIT 2").fetchall()
relic = conn.execute(
    "SELECT unique_name, name FROM relics WHERE unique_name LIKE '%Platinum' "
    "ORDER BY unique_name").fetchone()
dbq.set_part_count(conn, part["unique_name"], 3, "manual")
dbq.set_item_count(conn, built["unique_name"], 1, "manual")
dbq.set_item_mastered(conn, built["unique_name"], "manual")
dbq.set_item_mastered(conn, sold["unique_name"], "profile")    # count 0, no time
dbq.set_relic_count(conn, relic["unique_name"], 7, "video")    # SQLite's time
conn.commit()

data = written()
for rows, fields in (
        (data["parts"], {"unique_name", "name", "item", "needed", "blueprint",
                         "count", "source", "updated_at"}),
        (data["items"], {"unique_name", "name", "category", "prime", "count",
                         "mastered", "source", "updated_at"}),
        (data["relics"], {"unique_name", "name", "count", "source",
                          "updated_at"})):
    check(all(set(row) == fields for row in rows), f"the fields: {rows}")


def plain(rows, *keys):
    return [tuple(row[key] for key in keys) for row in rows]


check(plain(data["parts"], "unique_name", "name", "count", "source")
      == [(part["unique_name"], part["name"], 3, "manual")], f"{data['parts']}")
check(plain(data["items"], "unique_name", "name", "count", "mastered")
      == [(built["unique_name"], built["name"], 1, True),
          (sold["unique_name"], sold["name"], 0, True)], f"{data['items']}")
check(plain(data["parts"], "item", "needed", "blueprint")
      == [(part["item_unique"], part["count_needed"], True)],
      f"what the part is: {data['parts']}")
check(plain(data["items"], "category", "prime")
      == [(built["category"], True), (sold["category"], True)],
      f"what the items are: {data['items']}")
check(plain(data["relics"], "unique_name", "name", "count")
      == [(relic["unique_name"], relic["name"] + " [Radiant]", 7)],
      f"{data['relics']}")
for row in (data["parts"][0], data["items"][0], data["relics"][0]):
    check(TIME.fullmatch(row["updated_at"] or ""), f"the time: {row}")
check(data["items"][1]["updated_at"] is None, f"no time: {data['items'][1]}")

done = wf()
check(done.returncode == 0 and done.stdout == (
    "Parts held:\n"
    "  manual         1 kinds,     3 total\n"
    "Items built:\n"
    "  manual         1 kinds,     1 total\n"
    "  profile        1 kinds,     0 total\n"), f"without the option: {done.stdout!r}")

done = wf("--write", str(home / "no-such-folder" / "file.json"))
check(done.returncode == 1 and "Could not write" in done.stderr
      and "Traceback" not in done.stderr, f"a path that fails: {done.stderr}")

for problem in problems:
    print("FAIL:", problem)
print(f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)
