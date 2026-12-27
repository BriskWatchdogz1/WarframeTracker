#!/usr/bin/env python3
"""The language of the game: found, named and read.

Where the language comes from, how the name on a German reward screen is put
together, how readings are matched against those names, what is fetched for
them, and that an English game touches none of it. No network and no OCR: the
download is replaced, and the readings are strings.
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import io
import json
import lzma
import os
import sqlite3
import sys
import tempfile
import types
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

import cv2
import numpy as np

import pin_language  # noqa: E402,F401  the interface in English
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

_scratch = tempfile.TemporaryDirectory(prefix="wft-language-")
SCRATCH = Path(_scratch.name)
os.environ["XDG_CONFIG_HOME"] = str(SCRATCH / "config")
os.environ["XDG_DATA_HOME"] = str(SCRATCH / "data")

import german_data as G  # noqa: E402
from wft import config as config_mod, gamelang  # noqa: E402
from wft.data import build as build_mod, db as dbq, localnames  # noqa: E402
from wft.data import publicexport as pe  # noqa: E402
from wft.inventory import ocrpool, pagemodel as pm, quantity  # noqa: E402
from wft.inventory import scan as scan_mod  # noqa: E402
from wft.relic import eelog, match as M, score as S  # noqa: E402

PROBLEMS: list[str] = []


def check(ok, text):
    if not ok:
        PROBLEMS.append(text)


cfg = config_mod.load()
LOG = SCRATCH / "EE.log"
cfg.override("paths.ee_log", str(LOG))


def check_detection():
    check(gamelang.current(cfg).code == "en", "no log is not English")
    LOG.write_text(G.LOG_DE)
    found = gamelang.current(cfg)
    check((found.code, found.source) == ("de", "from the game log"),
          f"a German log gave {found}")
    check(gamelang.from_log("x Process Command-line: -a -language:de -b") == "de",
          "the command line alone is not read")
    check(gamelang.from_log("Process Command-line: -language:en\n"
                            "Using language: _de") == "de",
          "the language in use does not count before the command line")
    LOG.write_text("3.0 Sys [Info]: Using language: _ja\n")
    found = gamelang.current(cfg)
    check(found.code == "en" and "'ja'" in found.source,
          f"an unknown language gave {found}")
    LOG.write_text("nothing about it\n")
    check(gamelang.current(cfg).code == "en", "a silent log is not English")
    cfg.override("game.language", "de")
    check(gamelang.current(cfg).code == "de", "the setting does not decide")
    cfg.override("game.language", "xx")
    check(gamelang.current(cfg).code == "en", "a damaged setting is not auto")
    cfg.override("game.language", "auto")


def check_folding():
    plain = "Silva & \u00c4gis | [30]"
    check(gamelang.fold(plain, "en") == plain, "English text was changed")
    check(gamelang.fold("Geh\u00e4\u00adu\u00dfe", "de") == "Gehausse",
          "German letters or the soft hyphen are not folded")
    check(M.normalise("Braton Prime: Schaft") == "Braton Prime Schaft",
          "the colon stays")
    for word in gamelang.LANGUAGES["de"].refinements:
        got = M.normalise(f"Lex Prime Lauf [{word}]", "de")
        check(got == "Lex Prime Lauf", f"refinement {word!r} stays: {got!r}")
        # The game's dialogs write the refinement in capitals.
        got = M.normalise(f"Lex Prime Lauf [{word.upper()}]", "de")
        check(got == "Lex Prime Lauf", f"refinement {word.upper()!r} stays: {got!r}")
    # One word per refinement, as the game's string table has them
    # (INTAKT, \u00dcBERRAGEND, MAKELLOS, STRAHLEND), in the order of the English ones.
    german = [gamelang.fold(word, "de").upper()
              for word in gamelang.LANGUAGES["de"].refinements]
    check(german == ["INTAKT", "UBERRAGEND", "MAKELLOS", "STRAHLEND"],
          f"the German refinements are {german}")
    check(len(gamelang.LANGUAGES["en"].refinements) == 4, "English refinements")


def check_names():
    names = {unique: gamelang.clean(de) for unique, (_en, de) in G.NAMES.items()}
    items = sorted({item for _p, item, _a, _b in G.PARTS})
    shown = localnames.compose(G.PARTS, items, G.RECIPES, names, "de")
    for unique, expected in G.SHOWN.items():
        check(shown.get(unique) == expected,
              f"{unique}: shown as {shown.get(unique)!r}, not {expected!r}")
    check("/T/UnnamedBlueprint" not in shown, "a name was made up")


def candidates():
    english = {unique: en for unique, (en, _de) in G.NAMES.items()}
    found = []
    for unique, shown in G.SHOWN.items():
        name = english.get(unique) or unique
        if unique.endswith("Blueprint"):
            built = G.RECIPES[unique]
            name = f"{english[built]} Blueprint"
        found.append(M.Candidate(unique, name, read_as=shown))
    return found


def check_matching():
    listed = candidates()
    for raw, expected in G.READINGS:
        found = M.match(raw.replace("\n", " "), listed, language="de")
        check(found.name == expected,
              f"{raw!r} -> {found.name!r} ({found.score:.0f}), not {expected!r}")
    word = gamelang.LANGUAGES["de"].blueprint
    check(M.match(word, listed, language="de").part_unique is None,
          "the word for blueprint alone was taken for a part")


def fill(connection):
    for unique, item, alias, is_blueprint in G.PARTS:
        connection.execute(
            "INSERT OR REPLACE INTO parts(unique_name,name,item_unique,"
            "count_needed,is_blueprint,alias_of) VALUES(?,?,?,1,?,?)",
            (unique, unique, item, is_blueprint, alias))
        connection.execute(
            "INSERT OR REPLACE INTO relic_rewards(relic_unique,part_unique,"
            "rarity) VALUES('/T/Relic',?,'COMMON')", (unique,))
    connection.commit()


def check_a_name_that_ends_another():
    """Nine pairs of prime names are one name with letters before it (Bronco and
    Akbronco). A stray letter from the card's picture before the short name
    made the long one win, with a score that looked sure, in every language."""
    pairs = (("Bronco Prime", "Akbronco Prime"), ("Lex Prime", "Aklex Prime"),
             ("Fang Prime", "Sarofang Prime"), ("Bo Prime", "Limbo Prime"))
    shapes = {"en": "{item} Blueprint", "pl": "{item} \u2014 Schemat",
              "pt": "{item} (Diagrama)", "es": "Plano de {item}"}
    for code, shape in shapes.items():
        listed = [M.Candidate(f"/{item}/{part}", f"{item} {part}",
                              read_as=None if code == "en" else
                              (shape.format(item=item) if part == "Blueprint"
                               else f"{item} {part}"))
                  for pair in pairs for item in pair
                  for part in ("Blueprint", "Barrel")]
        for short, long in pairs:
            for item, noise, expected in (
                    (short, "A ", short), (short, "AZ ' ", short),
                    (short, "", short), (long, "", long),
                    (long, "| ", long)):
                written = noise + shape.format(item=item)
                found = M.match(written, listed, language=code)
                check(found.name == f"{expected} Blueprint",
                      f"{code}: {written!r} -> {found.name!r} ({found.score:.0f})")
            # The long name read with a gap in it stays the long name.
            gap = len(long.split()[0]) - len(short.split()[0])
            split = shape.format(item=f"{long[:gap]} {long[gap:]}")
            found = M.match(split, listed, language=code)
            check(found.name == f"{long} Blueprint",
                  f"{code}: {split!r} -> {found.name!r} ({found.score:.0f})")


def check_fetch_and_build():
    files = list(cfg.get("sources.local_manifests"))
    asked: list[str] = []
    weapons = [{"uniqueName": unique, "name": de}
               for unique, (_en, de) in G.NAMES.items()]

    def fetch(url, limit=0):
        asked.append(url)
        if url.endswith(".lzma"):
            lines = "".join(f"{name.format(language='de')}!h1\r\n" for name in files)
            return lzma.compress(lines.encode(), format=lzma.FORMAT_ALONE)
        key = url.rsplit("/", 1)[1].split("_")[0]
        return json.dumps({key: weapons if key == "ExportWeapons" else []}).encode()

    real, pe._fetch = pe._fetch, fetch
    try:
        check(localnames.refresh(cfg, "en") == 0 and not asked,
              "an English game fetched names")
        got = localnames.refresh(cfg, "de")
        check(got == len(files), f"{got} German manifests, not {len(files)}")
        check(asked[0].endswith("index_de.txt.lzma"), f"index asked: {asked[0]}")
        check(all("_de.json" in url for url in asked[1:]), "not the German files")
        asked.clear()
        check(localnames.refresh(cfg, "de") == 0 and len(asked) == 1,
              "unchanged manifests were downloaded again")
    finally:
        pe._fetch = real

    (cfg.manifest_dir / "ExportRecipes_en.json").write_text(json.dumps(
        {"ExportRecipes": [{"uniqueName": k, "resultType": v}
                           for k, v in G.RECIPES.items()]}))
    connection = dbq.connect(cfg.db_path)
    fill(connection)
    check(localnames.missing_text(cfg, "de") is not None,
          "names not there are not said to be missing")

    statements: list[str] = []
    connection.set_trace_callback(statements.append)
    check(localnames.build(cfg, connection, "en", build_mod._clean_name) == 0,
          "an English build wrote names")
    M.all_prime_parts(connection)
    M.candidates_for_relics(connection, ["/T/Relic"])
    check(dbq.display_name(connection, "/T/LexReceiver", "en", "Lex") == "Lex",
          "the English name was replaced")
    S.load_reward(connection, "/T/LexReceiver", 1, "raw")
    check(not [s for s in statements if "local_names" in s],
          "an English game touched local_names")
    connection.set_trace_callback(None)

    check(localnames.build(cfg, connection, "de", build_mod._clean_name) > 0,
          "the German build wrote nothing")
    connection.commit()
    check(localnames.missing_text(cfg, "de") is None,
          "names that are there are said to be missing")
    check(dbq.display_name(connection, "/T/Buckle", "de", "x")
          == G.SHOWN["/T/Buckle"], "the soft hyphen is shown")
    found = {c.part_unique: c.read_as
             for c in M.all_prime_parts(connection, "de")}
    for unique, expected in G.SHOWN.items():
        check(found.get(unique) == expected, f"candidate {unique}: {found.get(unique)!r}")

    reward = S.load_reward(connection, "/T/LexReceiver", 1, "raw", language="de")
    check(reward.shown_name == G.SHOWN["/T/LexReceiver"]
          and reward.name == "/T/LexReceiver",
          f"reward names: {reward.name!r}, {reward.shown_name!r}")
    verdict = S.rank([reward])
    check(reward.shown_name in verdict.shown_headline,
          f"banner line: {verdict.shown_headline!r}")
    check(reward.shown_name not in verdict.headline,
          f"the log line is not English: {verdict.headline!r}")
    connection.close()


_LOADER = ("{t}00 Sys [Info]: Resource load completed 0x1 (/Temp/LocalPlayer_1)\n"
           "{t}10 Game [Info]: Someone loadout loader finished.\n"
           "{t}20 Sys [Info]: ResourceLoader 0x2 (/Lotus/Types/Game/Projections/"
           "T2VoidProjectionExamplePlatinum) Found 3 items\n")
_SCREEN = "200.000 Script [Info]: VoidProjections: OpenVoidProjectionRewardScreen\n"


def _dialog(at, sentence, relic):
    return (f"{at} Script [Info]: Dialog::CreateOkCancel(description="
            f"{sentence.format(relic=relic)}, leftItem=/Menu/Confirm_Item_Ok)\n")


def check_log_dialogs():
    """The relic from the dialogs of a log in another language."""
    path = SCRATCH / "dialogs.log"
    before, after = G.INVENTED_RELICS
    body = (_dialog("100.000", G.INVENTED_REFINE, before)
            + _dialog("102.000", G.INVENTED_EQUIP, after)
            + _LOADER.format(t="150.0") + _SCREEN)
    path.write_text(body, encoding="utf-8")

    check(eelog.reads_dialogs("en") and not eelog.reads_dialogs("de"),
          "which languages have their dialog sentences")
    own = eelog.own_relic(str(path), "de")
    check(own is not None and own.name is None and own.source == "local loader"
          and own.refinement == "Platinum"
          and own.unique.endswith("T2VoidProjectionExamplePlatinum"),
          f"a German log without known sentences gave {own}")

    real = gamelang.LANGUAGES["de"]
    gamelang.LANGUAGES["de"] = dataclasses.replace(
        real, equip_sentence=G.INVENTED_EQUIP, refine_sentence=G.INVENTED_REFINE)
    try:
        own = eelog.own_relic(str(path), "de")
        check(own is not None and (own.name, own.refinement, own.refined_from,
                                   own.source)
              == ("Meso D8 Relic", "Platinum", "Gold", "equip dialog"),
              f"a German log with its sentences gave {own}")
        check(eelog.own_relic(str(path), "en").source == "local loader",
              "the English sentences read a German dialog")
    finally:
        gamelang.LANGUAGES["de"] = real

    english = gamelang.LANGUAGES["en"]
    path.write_text(
        _dialog("100.000", english.refine_sentence + " 100 Void Traces",
                "Meso D8 Relic")
        + _dialog("102.000", english.equip_sentence,
                  "Meso D8 Relic [RADIANT]") + _SCREEN, encoding="utf-8")
    own = eelog.own_relic(str(path), "en")
    check(own is not None and (own.name, own.refinement, own.refined_from)
          == ("Meso D8 Relic", "Platinum", "Bronze"),
          f"the English dialogs gave {own}")


def check_game_names():
    """The one place the pages name things in the game's language."""
    connection = sqlite3.connect(":memory:")
    for table in ("parts", "items"):
        connection.execute(f"CREATE TABLE {table}(unique_name TEXT, name TEXT)")
    connection.execute("CREATE TABLE local_names(unique_name TEXT, "
                       "language TEXT, name TEXT)")
    connection.execute("CREATE TABLE relics(unique_name TEXT, name TEXT)")
    connection.executemany("INSERT INTO relics VALUES(?,?)", [
        ("/R/MesoD8", "Meso D8 Relic"), ("/R/Eterna", "Requiem Eterna Relic")])
    for unique, (english, german) in G.NAMES.items():
        table = "items" if english.endswith(("Prime", "Forma")) else "parts"
        connection.execute(f"INSERT INTO {table} VALUES(?,?)", (unique, english))
        connection.execute("INSERT INTO local_names VALUES(?, 'de', ?)",
                           (unique, gamelang.clean(german)))

    statements: list[str] = []
    connection.set_trace_callback(statements.append)
    plain = dbq.GameNames(connection, "en")
    check(not statements and not plain.active, "English asked the database")
    for text in ("Braton Prime Stock", "Meso D8 Relic [Radiant]"):
        check(plain(text) == text and plain.english(text) == text,
              f"English changed {text!r}")
    check(plain.refinement("RADIANT") == "Radiant", "English refinement")

    game = dbq.GameNames(connection, "de")
    stock = G.NAMES["/T/BratonStock"][1]
    check(game("Braton Prime Stock") == stock, "the part's name")
    check(game.unique("/T/BratonStock", "x") == stock, "by identifier")
    check(game("Something Else") == "Something Else", "a name was made up")
    check(game.short("Braton Prime Stock", "Braton Prime")
          == stock.split(": ")[1], f"short: {game.short('Braton Prime Stock', 'Braton Prime')!r}")
    for text in (stock, stock.lower().replace(":", ""), "Braton Prime Stock"):
        check(game.english(text) == "Braton Prime Stock",
              f"typed {text!r} -> {game.english(text)!r}")
    check(set(game.search("Braton Prime Stock")) >= {"Braton Prime Stock", stock},
          "a search does not take both names")

    bare, level = G.INVENTED_RELICS[1].split(" [")
    radiant = gamelang.LANGUAGES["de"].refinements[3]
    check(game("Meso D8 Relic") == bare, f"relic: {game('Meso D8 Relic')!r}")
    check(game("Meso D8 Relic [Radiant]") == f"{bare} [{radiant}]",
          f"refined relic: {game('Meso D8 Relic [Radiant]')!r}")
    for text in (f"{bare} [{radiant}]", f"{bare.lower()} {radiant[:5].lower()}",
                 f"{bare} [{level}"):
        check(game.english(text) == "Meso D8 Relic [Radiant]",
              f"typed {text!r} -> {game.english(text)!r}")
    check(game.english(bare) == "Meso D8 Relic", "typed relic without level")
    # A code that is a word comes back as the database spells it.
    eterna = game("Requiem Eterna Relic")
    for text in (eterna, eterna.lower(), f"{eterna} [{radiant}]"):
        want = "Requiem Eterna Relic" + (" [Radiant]" if "[" in text else "")
        check(game.english(text) == want,
              f"typed {text!r} -> {game.english(text)!r}")
    check(dbq.name_suggestions(stock.split()[-1][:-1], ["Braton Prime Stock"],
                               game=game) == [stock],
          "the German name is not suggested")
    check(dbq.name_suggestions("Stock", ["Braton Prime Stock"], game=game) == [stock],
          "the English name does not find the German one")
    connection.close()


def check_inventory_words():
    """The words of the inventory reading that differ by language."""
    english, german = gamelang.LANGUAGES["en"], gamelang.LANGUAGES["de"]
    check(english.generic_words == {"blueprint", "prime", "component", "part", "set"},
          f"English words that name nothing: {sorted(english.generic_words)}")
    for text in G.FRAGMENTS:
        check(scan_mod._is_fragment(M.normalise(text, "de"), "de"),
              f"{text!r} is not a fragment")
    check(not scan_mod._is_fragment(
        M.normalise(G.TILES[4][0], "de"), "de"), "a relic is a fragment")
    for word, level in zip(german.refinements, quantity._REFINEMENT_WORDS):
        for text in (f"x [{word}]", f"x {gamelang.fold(word, 'de').upper()}"):
            check(quantity.strip_refinement(text, "de") == ("x", level),
                  f"{text!r} -> {quantity.strip_refinement(text, 'de')}")
    check(quantity.strip_refinement("x [Radiant]") == ("x", "RADIANT"),
          "the English refinement is not read")
    for text, wanted in G.NORMALISED:
        got = M.normalise(text, "de")
        check(got == wanted, f"{text!r} -> {got!r}")

    asked: list[list[str]] = []
    done = type("Done", (), {"stdout": b"", "returncode": 0})
    real, ocrpool.subprocess.run = ocrpool.subprocess.run, (
        lambda command, **_kw: (asked.append(command), done)[1])
    try:
        for code in ("en", "de"):
            ocrpool._run_crop((0, b"x", 6, None, gamelang.of(code).tesseract))
    finally:
        ocrpool.subprocess.run = real
    check("-l" not in asked[0], f"English asks for a language: {asked[0]}")
    check(asked[1][-2:] == ["-l", "deu+eng"], f"German asks {asked[1]}")


def check_inventory_names():
    """A German inventory reads to the database's names."""
    connection = dbq.connect(Path(tempfile.mkdtemp()) / "inventory.sqlite")
    for unique, (english, _de) in G.INVENTORY_PARTS.items():
        connection.execute(
            "INSERT INTO parts(unique_name,name,item_unique,count_needed,"
            "is_blueprint) VALUES(?,?,NULL,1,0)", (unique, english))
    for number, name in enumerate(G.INVENTORY_RELICS):
        connection.execute("INSERT INTO relics(unique_name,name) VALUES(?,?)",
                           (f"/I/Relic{number}", name))
    connection.executemany(
        "INSERT INTO local_names(unique_name,language,name) VALUES(?,'de',?)",
        [(unique, german) for unique, (_en, german) in G.INVENTORY_PARTS.items()])
    check(localnames.screen_names_missing(connection, "de") is not None,
          "missing decoys are not said")
    tracked = [german for _en, german in G.INVENTORY_PARTS.values()]
    connection.executemany(
        "INSERT INTO local_decoys(name,language) VALUES(?,'de')",
        [(name,) for name in (*G.INVENTORY_DECOYS, *tracked)])
    check(localnames.screen_names_missing(connection, "de") is None,
          "decoys that are there are said to be missing")

    english = scan_mod.screen_lookup(connection, "en")
    check(type(english) is dict and english == scan_mod._tracked_names(connection),
          "the English lookup is not the plain one")
    lookup = scan_mod.screen_lookup(connection, "de")
    check(set(lookup) == set(english), "the German lookup lost names")
    names = scan_mod._names_of(lookup)
    check(len(lookup.decoys) == len(G.INVENTORY_DECOYS),
          f"a tracked name is a decoy: {lookup.decoys}")
    words = {w for n in lookup.decoys for w in n.lower().split() if len(w) >= 4}

    for reading, expected, refinement in G.TILES:
        got = scan_mod.decide_cell([reading.replace("\n", " ")], names,
                                   lookup.decoys, words)
        check((got.name, got.refinement) == (expected, refinement)
              and got.doubt is None,
              f"{reading!r} -> {got.name!r} {got.refinement} {got.doubt}")
    for reading in G.UNTRACKED_TILES:
        got = scan_mod.decide_cell([reading], names, lookup.decoys, words)
        check(got.name is None and got.dismissed_as,
              f"{reading!r} -> {got.name!r}")
    # A lost word of a name is doubted under the name the game writes.
    shown = G.INVENTORY_PARTS["/I/SnipetronStock"][1]
    got = scan_mod.decide_cell([shown.replace("ron", "r")], names,
                               lookup.decoys, words)
    check(got.name == "Snipetron Stock", f"damaged reading -> {got.name!r}")

    # A tile taken for a built item by the page reading alone, whose own band
    # reads the longer name of something untracked, goes; one whose band reads
    # a longer tracked name is asked about.
    helmet = M.normalise(G.QUALIFIED_DECOY, "de")
    item, shown_item = G.QUALIFIED_ITEM
    names.keys_of[item] = shown_item

    def held(column, name):
        return scan_mod.Candidate(column=column, row=0, name=name, score=100.0,
                                  reading=shown_item, sightings=2)

    tiles = [held(0, item), held(1, item), held(2, "Snipetron Stock")]
    seen = {
        (0, 0): [scan_mod.Decision(None, 60.0, 0.0, helmet, dismissed_as=helmet)],
        (1, 0): [scan_mod.Decision(None, 60.0, 0.0, "x", dismissed_as=helmet)],
        (2, 0): [scan_mod.Decision("Snipetron Vandal Stock", 100.0, 9.0, "x")],
    }
    names.keys_of["Snipetron Vandal Stock"] = names.keys_of["Snipetron Stock"] + " X"
    notes: list[str] = []
    scan_mod._heed_longer_names(tiles, names, seen, notes)
    check([t.column for t in tiles] == [1, 2],
          f"longer untracked name: left {[t.column for t in tiles]}")
    check(tiles[0].doubt is None, "a band that was not read well counts")
    check(tiles[1].alternative == "Snipetron Vandal Stock" and tiles[1].doubt,
          "a longer tracked name is not asked about")
    connection.close()


def check_built_items_are_proven():
    """A German built item is accepted only where its tile shows it."""
    for texts, accepted in G.SECOND_LINES:
        doubt = scan_mod._judge_built_item("Gara", texts,
                                           gamelang.of("de").blueprint)
        check((doubt is None) == accepted, f"{texts} -> {doubt!r}")

    def tile(column, name, rank=None, **more):
        more.setdefault("lead", 50.0)
        return scan_mod.Candidate(column=column, row=0, name=name, score=100.0,
                                  reading=name, sightings=3, rank=rank,
                                  item_unique=f"/I/{name}", **more)

    names = scan_mod.ScreenNames("de", {}, {})
    for name in ("Gara", "Mag"):
        names.keys_of[f"{name} Blueprint"] = name
    #: Ranked, without a blueprint to be mistaken for, a rank read below, none.
    tiles = [tile(0, "Gara", rank=30), tile(1, "Sibear"), tile(2, "Gara"),
             tile(3, "Mag")]
    below = {2: "Gara [30]", 3: "Mag"}
    visited: list = []

    def visit(wanted, *_args, **more):
        check(more.get("below", 0) > 0, "the lines under the box are not read")
        handler = _args[4]
        for candidate in wanted.values():
            visited.append(candidate.column)
            handler(candidate, np.full((200, 200, 3), candidate.column,
                                       dtype=np.uint8))

    def read(jobs, **_more):
        for index, job in enumerate(jobs):
            yield index, below[owners[index]]

    owners: list[int] = []
    saved = (scan_mod._visit_tiles, ocrpool.read_crops,
             scan_mod._name_band_image)

    def band(picture, *_args, **_more):
        owners.append(int(picture[0, 0, 0]))
        return picture

    scan_mod._visit_tiles, ocrpool.read_crops = visit, read
    scan_mod._name_band_image = band
    try:
        scan_mod._prove_built_items(tiles, names, {}, None, {}, {}, None, [],
                                    [], set(), None)
    finally:
        (scan_mod._visit_tiles, ocrpool.read_crops,
         scan_mod._name_band_image) = saved
    check(sorted(visited) == [2, 3], f"read again: {visited}")
    check([t.confident for t in tiles] == [True, True, True, False],
          f"accepted: {[t.confident for t in tiles]}")
    check(tiles[2].rank is None and tiles[3].alternative == "Mag Blueprint",
          "the question does not offer the blueprint")

    # The tile that did not show it is a built item does not stand for the one
    # that did.
    helmet, real = tile(0, "Gara", unproven=True), tile(1, "Gara")
    scan_mod._flag_repeated_items([helmet, real], [])
    check(helmet.repeat_of and not real.repeat_of,
          "an unproven tile is kept over a proven one")

    # The re-read for repeats cannot take the question back.
    asked = tile(0, "Gara", unproven=True, doubt="?")
    asked.score, asked.reading = 90.0, "Gar"

    def show(wanted, *args, **_more):
        for candidate in wanted.values():
            args[4](candidate, np.zeros((200, 200, 3), dtype=np.uint8))

    saved = (scan_mod._visit_tiles, ocrpool.read_crops,
             scan_mod._name_band_image)
    scan_mod._visit_tiles = show
    scan_mod._name_band_image = lambda picture, *_a, **_k: picture
    ocrpool.read_crops = lambda jobs, **_more: [(i, "Gara")
                                                for i in range(len(jobs))]
    try:
        scan_mod._attach_evidence(
            [asked], {}, None, {}, {},
            lookup={"Gara": types.SimpleNamespace(part=None, item="/I/Gara",
                                                  relic=None)})
    finally:
        (scan_mod._visit_tiles, ocrpool.read_crops,
         scan_mod._name_band_image) = saved
    check(asked.doubt == "?" and not asked.confident,
          "a re-read accepts a built item that was not proven")

    # A question whose tile reads an untracked two-line name in full goes; an
    # accepted row does not.
    full = M.normalise(G.TAIL_DECOY, "de")
    lost = [scan_mod.Candidate(column=column, row=0, name="Gara", score=100.0,
                               reading=G.TAIL_READING, sightings=3, lead=50.0,
                               doubt=doubt)
            for column, doubt in ((0, "?"), (1, None))]
    seen = {(c, 0): [scan_mod.Decision(None, 60.0, 0.0, full,
                                       dismissed_as=full)] for c in (0, 1)}
    names.keys_of["Gara"] = "Gara"
    scan_mod._heed_longer_names(lost, names, seen, [])
    check([t.column for t in lost] == [1],
          f"tail of an untracked name: left {[t.column for t in lost]}")


def check_command_line_language():
    """`wf scan` reads in the game's language, as the Import page does."""
    loader = SourceFileLoader("wf_cli", str(ROOT / "bin" / "wf"))
    cli = module_from_spec(spec_from_loader("wf_cli", loader))
    loader.exec_module(cli)
    asked: list = []

    def scan(*_args, **more):
        asked.append(more.get("language"))
        return scan_mod.ScanResult([], 0, 0, 0, 0, None, [])

    saved = scan_mod.scan, scan_mod.unreadable
    scan_mod.scan = scan
    scan_mod.unreadable = lambda _connection, _language: None
    try:
        for log, code in ((G.LOG_DE, "de"), ("", "en")):
            LOG.write_text(log)
            config_mod_load = cli.config.load
            cli.config.load = lambda: cfg
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out):
                    cli.cmd_scan(argparse.Namespace(video="x.webm", step=None,
                                                    list=False))
            finally:
                cli.config.load = config_mod_load
            check(asked[-1] == code, f"wf scan read {asked[-1]!r}, not {code!r}")
            check(gamelang.of(code).label in out.getvalue(),
                  "wf scan does not name the language")

        # A language that cannot be read here is said, and nothing is read.
        scan_mod.unreadable = lambda _connection, _language: "no such data"
        LOG.write_text(G.LOG_DE)
        config_mod_load = cli.config.load
        cli.config.load = lambda: cfg
        out = io.StringIO()
        before = len(asked)
        try:
            with contextlib.redirect_stdout(out):
                code = cli.cmd_scan(argparse.Namespace(video="x.webm", step=None,
                                                       list=False))
        finally:
            cli.config.load = config_mod_load
        check(code == 1 and len(asked) == before
              and "no such data" in out.getvalue(),
              f"wf scan of an unreadable language: {code}, {out.getvalue()!r}")
    finally:
        scan_mod.scan, scan_mod.unreadable = saved


def check_the_tab_that_lists_everything():
    """The inventory import knows the title of the tab that lists the whole
    inventory, where the game draws it, and nothing else."""
    def word(frame, text, x, y, scroll=0.0):
        # Sizes of a 2576x1449 picture; `y` is where it stands on the screen.
        return pm.Word(text, x, y - 16 + scroll, 70, 32, 90.0, frame)

    def shows(words, language="en", scrolls=None, sources=None):
        frames = {w.frame_index for w in words}
        return scan_mod.shows_whole_inventory(
            words, scrolls or {}, dict.fromkeys(frames, 1449),
            sources or {}, language)

    def recording(text, x=128, y=168, frames=range(4)):
        return [word(f, text, x, y, 300.0 * f) for f in frames]

    scrolls = {f: 300.0 * f for f in range(12)}
    check(shows(recording("ALL"), scrolls=scrolls), "the tab ALL is not seen")
    check(shows(recording("ALLE"), "de", scrolls), "the tab ALLE is not seen")
    check(not shows(recording("ALL"), "de", scrolls),
          "the English title counts in a German game")
    check(not shows(recording("WARFRAMES"), scrolls=scrolls),
          "the tab WARFRAMES counts as the whole inventory")
    check(not shows(recording("ALL", x=1200), scrolls=scrolls),
          "ALL to the right of the title counts")
    check(not shows(recording("ALL", y=700), scrolls=scrolls),
          "ALL among the tiles counts")
    # A recording of one tab that starts on the first one for a moment.
    switched = (recording("ALL", frames=range(2))
                + recording("WARFRAMES", frames=range(2, 12)))
    check(not shows(switched, scrolls=scrolls),
          "a recording that only starts on ALL counts")
    # In a folder one such file is enough, however long the others are.
    folder = (recording("WARFRAMES", frames=range(8))
              + recording("ALL", frames=range(8, 9)))
    check(shows(folder, scrolls=scrolls, sources={8: 1}),
          "one screenshot of ALL in a folder is not seen")


def check_an_unreadable_language_is_refused():
    """Without tesseract's data or the game's names a scan says why at once,
    instead of reading for twenty minutes and naming nothing right."""
    connection = sqlite3.connect(":memory:")
    connection.executescript((ROOT / "wft" / "data" / "schema.sql").read_text())
    saved = gamelang.ocr_problem
    try:
        gamelang.ocr_problem = lambda _language: "no German data"
        check(scan_mod.unreadable(connection, "en") is None,
              "English is held unreadable")
        check(scan_mod.unreadable(connection, "de") == "no German data",
              "missing language data is not said")
        gamelang.ocr_problem = lambda _language: None
        said = scan_mod.unreadable(connection, "de")
        check(said is not None and "update the game data" in said,
              f"missing names are not said: {said!r}")
        # The scan itself refuses, before it opens the recording: the path
        # does not exist, and no error about that is raised.
        result = scan_mod.scan("/nonexistent/recording.webm", connection,
                               language="de")
        check(result.grid is None and result.notes == [said]
              and result.language == "de" and not result.candidates,
              f"an unreadable language was scanned: {result.notes}")
        connection.execute("INSERT INTO local_names(unique_name,language,name) "
                           "VALUES('/I/A','de','A')")
        connection.execute("INSERT INTO local_decoys(name,language) "
                           "VALUES('Etwas','de')")
        check(scan_mod.unreadable(connection, "de") is None,
              "a language with data and names is held unreadable")
    finally:
        gamelang.ocr_problem = saved
        connection.close()


#: The six languages built from the game's tables alone: a blueprint's name,
#: a warframe's part, a weapon's part, a refined relic as the screen shows them,
#: and one of them as a reading without its accents gives it. The umlauts are
#: escaped: only the files of German test data hold them.
_NEW = {
    "fr": ("Braton Prime (Sch\u00e9ma)", "Rhino Prime - Ch\u00e2ssis",
           "Braton Prime - Canon", "Relique Lith A1 [\u00c9clatante]",
           "RHINO PRIME CHASSIS"),
    "es": ("Plano de Braton Prime", "Chasis de Rhino Prime",
           "Ca\u00f1\u00f3n de Braton Prime", "Reliquia Lith A1 [Radiante]",
           "Canon de Braton Prime"),
    "it": ("Braton Prime (Schema)", "Rhino Prime - Chassis",
           "Braton Prime - Canna", "Reliquia Lith A1 [Radiante]",
           "Braton Prime Sch\u00e8ma"),
    "pt": ("Braton Prime (Diagrama)", "Rhino Prime: Chassi",
           "Braton Prime: Cano", "Rel\u00edquia Lith A1 [Radiante]",
           "Reliquia Lith A1"),
    "pl": ("Braton Prime \u2014 SCHEMAT", "Rhino Prime: Pow\u0142oka",
           "Braton Prime: Lufa", "Relikt Lith A1 [Promienny]",
           "Rhino Prime Powloka"),
    "tr": ("Braton Prime Kal\u0131p", "Rhino Prime G\u00f6vde",
           "Braton Prime Namlu", "Lith A1 Relik [G\u00f6z Al\u0131c\u0131]",
           "Rhino Prime Govde"),
}
#: The title of the tab that lists everything, where a picture showed it.
_WHOLE_TAB = {"fr": "TOUT", "es": "TODOS", "it": "", "pt": "",
              "pl": "WSZYSTKO", "tr": "T\u00dcM\u00dc"}
_NEW_PARTS = (("/N/Blueprint", "Braton Prime Blueprint", "/N/Braton", 1),
              ("/N/Chassis", "Rhino Prime Chassis", "/N/Rhino", 0),
              ("/N/Barrel", "Braton Prime Barrel", "/N/Braton", 0))
_NEW_ITEMS = (("/N/Braton", "Braton Prime"), ("/N/Rhino", "Rhino Prime"))


def check_new_languages():
    check(gamelang.RELEASED == tuple(gamelang.LANGUAGES)
          and gamelang.SETTINGS == ("auto", *gamelang.LANGUAGES),
          "a language the tracker reads is not offered")
    for code, (blueprint, chassis, barrel, relic, unaccented) in _NEW.items():
        entry = gamelang.LANGUAGES[code]
        check(entry.untried and entry.base_letters, f"{code} is not marked")
        # Read off pictures where one showed it; nothing is made up for the rest.
        check(entry.whole_tab == _WHOLE_TAB[code] and "/" in entry.reward_header
              and (entry.equip_sentence, entry.refine_sentence) == (None, None),
              f"{code}: a word nobody saw is filled in, or one seen is gone")
        check(not eelog.reads_dialogs(code), f"{code} has dialog sentences")
        check(not scan_mod.shows_whole_inventory(
            [pm.Word("", 0.0, 0.0, 1.0, 1.0, 90.0, 0)], {}, {0: 1449}, {}, code),
            f"{code}: a tab without a known title was found")

        LOG.write_text(f"3.0 Sys [Info]: Using language: _{code}\n")
        check(gamelang.current(cfg).code == code, f"{code} is not taken from the log")
        cfg.override("game.language", code)
        check(gamelang.current(cfg).code == code, f"{code} cannot be set")
        cfg.override("game.language", "auto")

        connection = dbq.connect(Path(tempfile.mkdtemp()) / "new.sqlite")
        for unique, name, item, is_blueprint in _NEW_PARTS:
            connection.execute(
                "INSERT INTO parts(unique_name,name,item_unique,count_needed,"
                "is_blueprint) VALUES(?,?,?,1,?)",
                (unique, name, item, is_blueprint))
            connection.execute(
                "INSERT INTO relic_rewards(relic_unique,part_unique,rarity) "
                "VALUES('/N/Relic',?,'COMMON')", (unique,))
        for unique, name in _NEW_ITEMS:
            connection.execute("INSERT INTO items(unique_name,name,category) "
                               "VALUES(?,?,'weapon')", (unique, name))
        connection.execute("INSERT INTO relics(unique_name,name) "
                           "VALUES('/N/Relic','Lith A1 Relic')")
        shown = localnames.compose(
            [(u, i, None, b) for u, _n, i, b in _NEW_PARTS],
            [u for u, _n in _NEW_ITEMS], {"/N/Blueprint": "/N/Braton"},
            {**dict(_NEW_ITEMS), "/N/Chassis": chassis, "/N/Barrel": barrel},
            code)
        check(shown.get("/N/Blueprint") == blueprint,
              f"{code}: blueprint shown as {shown.get('/N/Blueprint')!r}")
        connection.executemany(
            "INSERT INTO local_names(unique_name,language,name) VALUES(?,?,?)",
            [(unique, code, name) for unique, name in shown.items()])

        game = dbq.GameNames(connection, code)
        lookup = scan_mod.screen_lookup(connection, code)
        names = scan_mod._names_of(lookup)
        candidates_ = M.all_prime_parts(connection, code)
        for _u, english, item, _b in _NEW_PARTS:
            written = game(english)
            found = M.match(written, candidates_, language=code)
            got = scan_mod.decide_cell([written], names, [], set())
            check(found.name == english and (got.name, got.doubt) == (english, None),
                  f"{code}: {written!r} -> {found.name!r}, {got.name!r} {got.doubt}")
            check(game.english(written) == english,
                  f"{code}: typed {written!r} -> {game.english(written)!r}")
            short = game.short(english, dict(_NEW_ITEMS)[item])
            check(short and "Prime" not in short and short in written,
                  f"{code}: short of {written!r} is {short!r}")
        reward = S.load_reward(connection, "/N/Barrel", 1, "raw", language=code)
        check(reward.shown_name == barrel, f"{code}: reward {reward.shown_name!r}")

        got = scan_mod.decide_cell([relic], names, [], set())
        check((got.name, got.refinement, got.doubt)
              == ("Lith A1 Relic", "RADIANT", None),
              f"{code}: {relic!r} -> {got.name!r} {got.refinement} {got.doubt}")
        check(game("Lith A1 Relic [Radiant]") == relic
              and game.english(relic) == "Lith A1 Relic [Radiant]",
              f"{code}: relic {game('Lith A1 Relic [Radiant]')!r}, "
              f"{game.english(relic)!r}")
        check(scan_mod.decide_cell([unaccented], names, [], set()).name is not None,
              f"{code}: {unaccented!r} is not read")
        # The word that tells a name apart is the item's, wherever it stands.
        for key in names:
            if "Rhino" in key or "Braton" in key:
                check(names.heads[key] in ("Rhino", "Braton"),
                      f"{code}: {key!r} is told apart by {names.heads[key]!r}")
        word = entry.blueprint
        check(scan_mod._judge_built_item("Gara", [gamelang.fold(word, code)],
                                         word, code) is not None
              and scan_mod._judge_built_item("Gara", ["Gara [30]"], word,
                                             code) is None,
              f"{code}: the proof of a built item")
        check(scan_mod._is_fragment(M.normalise(word, code), code)
              and M.match(word, candidates_, language=code).part_unique is None,
              f"{code}: the word for blueprint alone names something")
        connection.close()
    check(dbq.GameNames(sqlite3.connect(":memory:"), "en").short(
        "Braton Prime Barrel", "Braton Prime") == "Barrel", "English short name")
    check(gamelang.era_shown("Requiem", "es") == "R\u00e9quiem"
          and gamelang.era_english("R\u00e9quiem") == "Requiem", "the Requiem era")


def main() -> int:
    check_detection()
    check_folding()
    check_names()
    check_matching()
    check_a_name_that_ends_another()
    check_fetch_and_build()
    check_log_dialogs()
    check_game_names()
    check_inventory_words()
    check_inventory_names()
    check_built_items_are_proven()
    check_the_tab_that_lists_everything()
    check_command_line_language()
    check_an_unreadable_language_is_refused()
    check_new_languages()
    for problem in PROBLEMS:
        print(f"FAIL  {problem}")
    print("OK" if not PROBLEMS else f"{len(PROBLEMS)} problem(s)")
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
