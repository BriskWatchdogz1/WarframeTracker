"""The second name of a thing: what the game calls it in its own language.

The database is English throughout; ranking, inventory, prices and booking use
those names and `unique_name`. This module adds the names of the game's language
in the table `local_names`, from the manifests of that language, for the reading
of the reward screen and for showing a name the way the player sees it.

What the reward screen shows is not always a name of the manifests: a blueprint
has none there, and is shown as the name of what it builds with the language's
word for blueprint. `compose` is the one place that puts it together.

With the game in English nothing here does anything.
"""
from __future__ import annotations

import sqlite3

from wft import gamelang
from wft.config import DB_NAME
from wft.data import publicexport as pe
from wft.i18n import msg

#: A shorter name is likelier to collide with a tracked one than to describe
#: anything; the English decoys cut at the same length.
_SHORTEST_DECOY = 5

#: Which blueprint builds what is the same in every language.
_RECIPES = "ExportRecipes_en.json"


def _filenames(cfg, language: str) -> list[str]:
    return [str(name).format(language=language)
            for name in cfg.get("sources.local_manifests", [])]


def refresh(cfg, language: str, *, force: bool = False,
            report=lambda _msg: None) -> int:
    """Download the manifests of `language` that changed; returns how many.

    Called by the reference data update only, so it runs as often as the
    English one and no more. English asks nothing.
    """
    if language == gamelang.DEFAULT:
        return 0
    label = gamelang.of(language).label
    index = pe.fetch_index(cfg, str(cfg.get("sources.local_index_url"))
                           .format(language=language))
    wanted = [name for name in _filenames(cfg, language) if name in index]
    targets = ([index[name] for name in wanted] if force
               else pe.outdated(cfg, index, wanted))
    if not targets:
        report(msg("{language} names: manifests unchanged.", language=label))
        return 0
    report(msg("{language} names: downloading {count} manifest(s)...",
               language=label, count=len(targets)))
    pe.download(cfg, targets,
                progress=lambda name, i, n: report(f"  [{i}/{n}] {name}"))
    return len(targets)


def compose(parts, items, recipes: dict[str, str], names: dict[str, str],
            language: str) -> dict[str, str]:
    """{unique_name: name in `language`} for the given parts and items.

    `parts` holds `(unique_name, item_unique, alias_of, is_blueprint)`, `items`
    unique names, `recipes` maps a blueprint to what it builds, `names` the
    manifests' names of that language by unique name. A part with a name of its
    own is shown under it; a blueprint under the name of what it builds and the
    word for blueprint, put together as the language does it. Nothing is made up: a thing the manifests cannot name
    gets no entry, and is shown in English.
    """
    shown = {unique: names[unique] for unique in items if unique in names}
    for unique, item_unique, alias_of, is_blueprint in parts:
        if unique in names:
            shown[unique] = names[unique]
        elif is_blueprint:
            for built in (recipes.get(unique), alias_of, item_unique):
                if built in names:
                    shown[unique] = gamelang.blueprint_name(names[built], language)
                    break
    return shown


def build(cfg, connection: sqlite3.Connection, language: str,
          clean_name) -> int:
    """Refill `local_names` for `language` from its manifests; returns the rows.

    Without any of the manifests (not downloaded yet) the table stays as it is.
    `clean_name` is the build's own cleaning of a manifest name.
    """
    if language == gamelang.DEFAULT:
        return 0
    names: dict[str, str] = {}
    for filename in _filenames(cfg, language):
        for section in pe.manifest_sections(cfg, filename).values():
            for entry in section:
                unique = entry.get("uniqueName")
                name = clean_name(gamelang.clean(entry.get("name") or ""))
                if unique and name:
                    names[unique] = name
    if not names:
        return 0
    recipes = {r["uniqueName"]: r.get("resultType")
               for r in pe.read_manifest(cfg, _RECIPES) if r.get("uniqueName")}
    parts = connection.execute(
        "SELECT unique_name, item_unique, alias_of, is_blueprint FROM parts").fetchall()
    items = [row[0] for row in connection.execute("SELECT unique_name FROM items")]
    shown = compose([tuple(row) for row in parts], items, recipes, names, language)
    # Every other name the manifests hold, and the blueprint of each: what the
    # inventory shows beside the tracked things, recorded so that it can be
    # recognised and dismissed. A tracked thing's name among them does no harm,
    # the scan drops those.
    known = {name for name in names.values() if len(name) >= _SHORTEST_DECOY}
    known |= {gamelang.blueprint_name(name, language) for name in known}
    connection.execute("DELETE FROM local_decoys WHERE language = ?", (language,))
    connection.executemany(
        "INSERT INTO local_decoys(name, language) VALUES(?,?)",
        [(name, language) for name in sorted(known)])
    connection.execute("DELETE FROM local_names WHERE language = ?", (language,))
    connection.executemany(
        "INSERT INTO local_names(unique_name, language, name) VALUES(?,?,?)",
        [(unique, language, name) for unique, name in shown.items()])
    return len(shown)


def decoys(connection: sqlite3.Connection, language: str) -> list[str]:
    """The names held to be dismissed in `language`; none when not there."""
    try:
        return [row[0] for row in connection.execute(
            "SELECT name FROM local_decoys WHERE language = ? ORDER BY name",
            (language,))]
    except sqlite3.Error:
        return []


def screen_names_missing(connection: sqlite3.Connection,
                         language: str) -> str | None:
    """What an inventory reading in `language` lacks in the database, or None."""
    label = gamelang.of(language).label
    if not count(connection, language):
        return msg("the {language} names of the game are not downloaded yet: "
                   "update the game data, then read the recording again",
                   language=label)
    if not decoys(connection, language):
        return msg("the {language} names of the things that are not tracked "
                   "are missing: update the game data, or they may be read as "
                   "tracked ones", language=label)
    return None


def count(connection: sqlite3.Connection, language: str) -> int:
    """Names held for `language`; 0 when the table is not there."""
    try:
        return connection.execute(
            "SELECT COUNT(*) FROM local_names WHERE language = ?",
            (language,)).fetchone()[0]
    except sqlite3.Error:
        return 0


def missing_text(cfg, language: str) -> str | None:
    """What to say when the game's language has no names yet, or None."""
    if language == gamelang.DEFAULT:
        return None
    path = cfg.data_dir_path() / DB_NAME
    if path.is_file():
        connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            if count(connection, language):
                return None
        finally:
            connection.close()
    return msg("The {language} names of the game are not downloaded yet; update "
               "the game data", language=gamelang.of(language).label)
