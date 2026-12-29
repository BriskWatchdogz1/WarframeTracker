"""The catalogue of mods and arcanes, read off the Public Export.

Two smaller sources add what the export lacks, and the column `origin` says
which one a row is from: the market's item list (`market`, written by
`wft.market.upgrades.keep_listed`) and `data/curated/upgrades.toml`
(`curated`). Under one `uniqueName` the export wins over the market list, and
that over the curated file.

Kept apart from `items` and `parts`: a mod is neither a set piece nor equipment,
it has a rank, and the game carries many under the same name. So everything here
is keyed by `unique_name`; a name is only ever what gets shown.
"""
from __future__ import annotations

import re
import sqlite3
import tomllib
from pathlib import Path
from typing import NamedTuple

from wft.i18n import N_, join

KINDS = ("mod", "arcane")
#: Why a thing is not an ordinary collectable: None, or one of these.
SPECIALS = ("requiem", "riven", "operator", "conclave", "flawed", "hidden", "variant")
#: What is traded: a spare copy of one of these can be given away. None is an
#: ordinary thing. Only an ordinary thing is ever counted as missing.
TRADED_SPECIALS = (None, "conclave")
#: What a list of things names though nothing of it is held: what a player can
#: hold and enter. The other specials (riven, hidden, variant) are listed once
#: something of them is held, as is a shadow (see `shadows`).
ALWAYS_SHOWN = (None, "conclave", "flawed", "requiem", "operator")
#: A special in words, as a name is told apart by it.
SPECIAL_WORDS = {
    "requiem": N_("Requiem", "special of a mod"),
    "riven": N_("Riven", "special of a mod"),
    "operator": N_("Operator", "special of a mod"),
    "conclave": N_("Conclave", "special of a mod"),
    "flawed": N_("flawed", "special of a mod"),
    "hidden": N_("hidden", "special of a mod"),
    "variant": N_("variant", "special of a mod"),
}

#: The export says what a mod is only by where it is filed.
_PATHS = (("/Mods/Immortal/", "requiem"), ("/Mods/Randomized/", "riven"),
          ("/Mods/Antiques/", "operator"), ("/PvPMods/", "conclave"),
          ("/Beginner/", "flawed"))
#: A mod filed here under the name of one filed elsewhere is a weaker or a
#: second version of it, which no market list carries.
_VARIANT_PATHS = ("/Intermediate/", "/Expert/")

CURATED_FILE = (Path(__file__).resolve().parent.parent / "data" / "curated"
                / "upgrades.toml")
#: What a curated thing is keyed by, before its name without spaces and signs.
CURATED_PREFIX = "/Curated/Upgrades/"


class Upgrade(NamedTuple):
    unique_name: str
    name: str
    kind: str
    max_rank: int
    mod_type: str | None
    rarity: str | None
    special: str | None
    origin: str = "export"         # export | market | curated


def path_special(unique_name: str) -> str | None:
    """The special a `uniqueName` alone says a thing is, or None."""
    for path, special in _PATHS:
        if path in unique_name:
            return special
    return None


def classify(entry: dict, kind: str) -> str | None:
    """The special a manifest entry is, or None for an ordinary collectable.

    The path wins over the codex flag: a hidden Requiem mod is still a Requiem
    mod. An arcane without rank steps has nothing to collect and is hidden.
    """
    special = path_special(entry.get("uniqueName") or "")
    if special:
        return special
    if entry.get("excludeFromCodex"):
        return "hidden"
    if kind == "arcane" and not entry.get("levelStats"):
        return "hidden"
    return None


def rows_from_export(mods: list[dict], arcanes: list[dict],
                     avionics: list[dict] = ()) -> list[Upgrade]:
    """Manifest entries as rows.

    `mods` is `ExportUpgrades`, `arcanes` is `ExportRelicArcane` as it comes:
    its relics, the entries with rewards, are left out here. `avionics` is
    `ExportAvionics`, the Railjack mods, which carry no type of their own. An
    entry without a name is left out, since no page could show it.
    """
    rows: list[Upgrade] = []
    for kind, railjack, entries in (("mod", None, mods),
                                    ("mod", "RAILJACK", avionics),
                                    ("arcane", None, arcanes)):
        for entry in entries:
            unique = entry.get("uniqueName")
            name = (entry.get("name") or "").strip()
            if not unique or not name or "relicRewards" in entry:
                continue
            if kind == "mod":
                max_rank = int(entry.get("fusionLimit") or 0)
                mod_type = railjack or entry.get("type")
            else:
                max_rank = max(len(entry.get("levelStats") or []) - 1, 0)
                mod_type = None
            rows.append(Upgrade(unique, name, kind, max_rank, mod_type,
                                entry.get("rarity"), classify(entry, kind)))
    return _mark_variants(rows)


def _mark_variants(rows: list[Upgrade]) -> list[Upgrade]:
    """`rows` with the variants marked, which takes all of them to tell.

    A mod under one of `_VARIANT_PATHS` is one only next to an ordinary mod of
    its name outside them: a Primed mod is filed under "Expert" too and has a
    name of its own.
    """
    def filed_apart(row):
        return any(path in row.unique_name for path in _VARIANT_PATHS)

    plain = {row.name for row in rows
             if row.kind == "mod" and row.special is None and not filed_apart(row)}
    return [row._replace(special="variant")
            if row.kind == "mod" and row.special is None and row.name in plain
            and filed_apart(row) else row
            for row in rows]


def curated_rows() -> list[Upgrade]:
    """The things of the curated file, or none where there is no such file."""
    if not CURATED_FILE.is_file():
        return []
    with CURATED_FILE.open("rb") as handle:
        entries = tomllib.load(handle).get("upgrade", [])
    return [Upgrade(CURATED_PREFIX + re.sub(r"[^A-Za-z0-9]", "", entry["name"]),
                    entry["name"], entry["kind"], entry["max_rank"],
                    entry.get("mod_type"), None, None, "curated")
            for entry in entries]


def write(connection: sqlite3.Connection, rows: list[Upgrade]) -> None:
    """Add `rows`, each replacing what stood under its `uniqueName`."""
    connection.executemany(
        "INSERT OR REPLACE INTO upgrades"
        "(unique_name,name,kind,max_rank,mod_type,rarity,special,origin)"
        " VALUES(?,?,?,?,?,?,?,?)", rows)
    # What is a thing of its own now is no other one's alias.
    connection.executemany("DELETE FROM upgrade_aliases WHERE alias = ?",
                           [(row[0],) for row in rows])


def resolve(connection: sqlite3.Connection, unique_name: str) -> str:
    """The id the catalogue has the thing under, for one that comes from
    outside: an alias gives way to its thing, everything else (an id of the
    catalogue, an unknown one) comes back unchanged."""
    found = connection.execute(
        "SELECT a.unique_name FROM upgrade_aliases a "
        "JOIN upgrades u ON u.unique_name = a.unique_name "
        "WHERE a.alias = ? AND NOT EXISTS "
        "(SELECT 1 FROM upgrades WHERE unique_name = a.alias)",
        (unique_name,)).fetchone()
    return found[0] if found else unique_name


def retire_curated(connection: sqlite3.Connection) -> None:
    """Drop the curated rows a real source has caught up with.

    That is one ordinary thing of the same name and kind under its own
    `uniqueName`; what was held and journalled moves there. Where two things
    fit, nothing says which one is meant, and the curated row stays. The caller
    commits.
    """
    from wft.upgrades import holdings          # it imports this module

    # The data update hands over a connection that reads rows as tuples.
    rows_as = connection.row_factory
    connection.row_factory = sqlite3.Row
    try:
        _retire(connection, holdings)
    finally:
        connection.row_factory = rows_as


def _retire(connection: sqlite3.Connection, holdings) -> None:
    real: dict[tuple, list[str]] = {}
    for row in connection.execute(
            "SELECT unique_name, name, kind FROM upgrades "
            "WHERE origin != 'curated' AND special IS NULL"):
        real.setdefault((row["kind"], row["name"].casefold()),
                        []).append(row["unique_name"])
    for row in connection.execute(
            "SELECT unique_name, name, kind FROM upgrades "
            "WHERE origin = 'curated'").fetchall():
        found = real.get((row["kind"], row["name"].casefold()), [])
        if len(found) != 1:
            continue
        holdings.move(connection, row["unique_name"], found[0])
        connection.execute("DELETE FROM upgrades WHERE unique_name = ?",
                           (row["unique_name"],))


def store(connection: sqlite3.Connection, rows: list[Upgrade]) -> int:
    """Replace the rows of the export and the curated file with `rows`, and
    say how many the table holds now.

    The rows of the market list stay, except one that `rows` brings under the
    same `uniqueName`. The caller commits, so that a data update stays one
    transaction.
    """
    connection.execute("DELETE FROM upgrades WHERE origin != 'market'")
    write(connection, rows)
    retire_curated(connection)
    return connection.execute("SELECT COUNT(*) FROM upgrades").fetchone()[0]


def ensure(cfg, connection: sqlite3.Connection) -> int:
    """Fill a table without export rows from manifests already downloaded;
    asks no service.

    For a database that has its game data from before this table existed.
    Returns how many rows the table holds after writing: 0 where nothing was
    written because it is filled, a manifest is missing, or reading or writing
    failed.
    """
    from wft import logfile
    from wft.data import publicexport

    try:
        if connection.execute(
                "SELECT 1 FROM upgrades WHERE origin = 'export' LIMIT 1").fetchone():
            return 0
        mods = publicexport.read_manifest(cfg, "ExportUpgrades_en.json")
        arcanes = publicexport.read_manifest(cfg, "ExportRelicArcane_en.json")
        if not mods or not arcanes:
            return 0
        avionics = publicexport.manifest_sections(
            cfg, "ExportUpgrades_en.json").get("ExportAvionics", [])
        written = store(connection, rows_from_export(mods, arcanes, avionics)
                        + curated_rows())
        connection.commit()
        return written
    except Exception as exc:  # noqa: BLE001 - a start must not fail over this
        connection.rollback()
        logfile.limited("upgrades: the catalogue could not be filled: "
                        f"{type(exc).__name__}: {exc}")
        return 0


def ensure_at_start(cfg) -> None:
    """`ensure` on the configured database, for a program that is starting.

    Creates no database and never raises.
    """
    from wft import logfile
    from wft.data import db

    try:
        if not cfg.db_path.is_file():
            return
        connection = db.connect(cfg.db_path)
        try:
            ensure(cfg, connection)
        finally:
            connection.close()
    except Exception as exc:  # noqa: BLE001 - a start must not fail over this
        logfile.limited("upgrades: the catalogue could not be checked: "
                        f"{type(exc).__name__}: {exc}")


def get(connection: sqlite3.Connection, unique_name: str) -> sqlite3.Row | None:
    return connection.execute(
        "SELECT * FROM upgrades WHERE unique_name = ?", (unique_name,)).fetchone()


def all_of(connection: sqlite3.Connection, kind: str,
           collectable_only: bool = False) -> list[sqlite3.Row]:
    """Every row of a kind by name; `collectable_only` leaves out the specials."""
    ordinary = " AND special IS NULL" if collectable_only else ""
    return connection.execute(
        f"SELECT * FROM upgrades WHERE kind = ?{ordinary}"
        " ORDER BY name, unique_name", (kind,)).fetchall()


def shadows(connection: sqlite3.Connection) -> set[str]:
    """The ordinary things the market's list leaves out though it has another
    ordinary thing of their kind and name: leftovers of the game data nobody
    can tell from the real one. None without a stored market list.
    """
    listed, unlisted = set(), []
    for unique, name, kind, on_list in connection.execute(
            "SELECT u.unique_name, u.name, u.kind, m.unique_name IS NOT NULL "
            "FROM upgrades u LEFT JOIN market_upgrades m "
            "ON m.unique_name = u.unique_name WHERE u.special IS NULL"):
        if on_list:
            listed.add((kind, name.casefold()))
        else:
            unlisted.append((unique, (kind, name.casefold())))
    return {unique for unique, key in unlisted if key in listed}


def _traits(row: sqlite3.Row):
    """What can tell two things of one name apart, the most telling first:
    (what is compared, the word that says it)."""
    yield (lambda r: r["special"],
           lambda r: SPECIAL_WORDS.get(r["special"]))
    yield (lambda r: (r["mod_type"].title()
                      if r["mod_type"] not in (None, "---") else None),) * 2
    yield (lambda r: f"R{r['max_rank']}",) * 2


def display_name(connection: sqlite3.Connection, unique_name: str,
                 shadowed: set[str] | None = None, held=None) -> str:
    """The name, with as much added as it takes to be the only one of its kind.

    A name nobody else has stays as it is, and so does the one collectable among
    specials of the same name. Otherwise a suffix such as "(flawed)" or "(R10)"
    is added, and where nothing a player knows is left to tell them apart, a
    number: "(2)". A shadow nothing is held of does not count as a namesake.
    Never a piece of the `uniqueName`; an unknown one comes back unchanged.

    The result is the English text; where it has words of ours, `shown()` gives
    it in the interface's language. `shadowed` and `held` (the unique names
    something is held of) spare a caller naming many things the reading.
    """
    row = get(connection, unique_name)
    if row is None:
        return unique_name
    if shadowed is None:
        shadowed = shadows(connection)
    if held is None:
        held = {r[0] for r in connection.execute(
            "SELECT unique_name FROM owned_upgrades WHERE count > 0")}
    group = [r for r in connection.execute(
        "SELECT * FROM upgrades WHERE name = ?", (row["name"],))
        if r["unique_name"] == unique_name or r["unique_name"] in held
        or r["unique_name"] not in shadowed]
    ordinary = [r for r in group if r["special"] is None]
    if len(group) == 1 or (len(ordinary) == 1 and row["special"] is None):
        return row["name"]
    # The one the market lists comes first, so a number never lands on it.
    group.sort(key=lambda r: (r["unique_name"] in shadowed, r["unique_name"]))

    words: dict[str, list] = {r["unique_name"]: [] for r in group}
    keys: dict[str, list] = {r["unique_name"]: [] for r in group}

    def alike():
        found: dict[tuple, list] = {}
        for other in group:
            found.setdefault(tuple(keys[other["unique_name"]]), []).append(other)
        return found.values()

    for compared, word in _traits(row):
        for same in alike():
            if len(same) > 1 and len({compared(r) for r in same}) > 1:
                for other in same:
                    if compared(other):
                        keys[other["unique_name"]].append(str(compared(other)))
                        words[other["unique_name"]].append(word(other))
    for same in alike():
        for number, other in enumerate(same[1:], 2):
            words[other["unique_name"]].append(str(number))
    mine = words[unique_name]
    if not mine:
        return row["name"]
    return join("", [row["name"], " (", join(", ", mine), ")"])
