#!/usr/bin/env python3
"""The interface's texts (`wft.i18n`): every key is written out in the source,
the German table holds no text the source no longer has, its placeholders and
HTML tags are those of the English one, the files already converted show no
text past the catalogue, and the catalogue behaves.

    python3 tests/test_i18n.py                  the checks
    python3 tests/test_i18n.py --missing [PATH] also list the texts without a
                                                German one, of the files below PATH

While German is not released (`i18n.RELEASED`), a text without a German one is
counted and not a failure.
"""
from __future__ import annotations

import ast
import copy
import datetime
import os
import pickle
import re
import string
import sys
from pathlib import Path

import pin_language  # noqa: E402,F401  the interface in English

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from wft import i18n  # noqa: E402
from wft.i18n import de  # noqa: E402

#: The catalogue's functions, and how many of their first arguments are the key.
FUNCTIONS = {"t": 1, "msg": 1, "N_": 1, "tn": 2, "msgn": 2}
TAG = re.compile(r"</?[A-Za-z][^<>]*>")

problems: list[str] = []


def check(condition: bool, label: str) -> None:
    if not condition:
        problems.append(label)


def sources() -> list[Path]:
    """The program's Python files, the catalogue itself apart."""
    found = [path for folder in ("wft", "ui")
             for path in sorted((ROOT / folder).rglob("*.py"))
             if path.parent != ROOT / "wft" / "i18n"]
    return found + [ROOT / "bin" / "wf", ROOT / "bin" / "wf-gui"]


def keys_of(path: Path, found: dict, errors: list[str]) -> None:
    """Add the keys `path` uses to `found`: key -> (kind, where, english forms)."""
    name = path.relative_to(ROOT).as_posix()
    tree = ast.parse(path.read_text(encoding="utf-8"))
    imported: dict[str, str] = {}       # the name here -> the catalogue's
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "wft.i18n":
            imported.update({a.asname or a.name: a.name for a in node.names
                             if a.name in FUNCTIONS})
        elif isinstance(node, ast.ImportFrom) and node.module == "wft":
            modules.update(a.asname or a.name for a in node.names if a.name == "i18n")
    # A local of the same name would take the function's place.
    for node in ast.walk(tree):
        bound = None
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            bound = node.id
        elif isinstance(node, ast.arg):
            bound = node.arg
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            bound = node.name
        if bound in imported:
            errors.append(f"{name}:{node.lineno}: {bound!r} is bound here and "
                          f"is also the catalogue's function")
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        function = None
        if isinstance(node.func, ast.Name):
            function = imported.get(node.func.id)
        elif (isinstance(node.func, ast.Attribute)
              and isinstance(node.func.value, ast.Name)
              and node.func.value.id in modules and node.func.attr in FUNCTIONS):
            function = node.func.attr
        if function is None:
            continue
        where = f"{name}:{node.lineno}"
        count = FUNCTIONS[function]
        # N_ takes the context second; the others only by name.
        given = [k.value for k in node.keywords if k.arg == "context"]
        if function == "N_":
            given += node.args[1:2]
        parts = list(node.args[:count]) + given
        if len(node.args) < count or not all(
                isinstance(p, ast.Constant) and isinstance(p.value, str) for p in parts):
            errors.append(f"{where}: {function}() needs its text written out")
            continue
        english = tuple(a.value for a in node.args[:count])
        context = given[0].value if given else None
        if count == 1:
            key = english[0] if context is None else (context, english[0])
        else:
            key = english if context is None else (context, *english)
        kind = "plural" if count == 2 else "text"
        found.setdefault((kind, key), (where, english))


#: Files whose visible texts all go through the catalogue. A finished file is
#: added here; `check_converted` then allows no bare text in it where Qt shows
#: one. A place that stays as it is says why on its lines: `# i18n: ...`.
CONVERTED = [
    "ui/app.py", "ui/main_window.py",
    "ui/views/calibrate_dialog.py", "ui/views/fissure_view.py",
    "ui/views/plan_view.py", "ui/views/relic_control_view.py",
    "ui/views/relic_panel.py", "ui/views/setup_view.py",
    "ui/widgets/diamond.py", "ui/widgets/elided_label.py",
    "ui/widgets/filter_chips.py", "ui/widgets/key_picker.py",
    "ui/widgets/messages.py", "ui/widgets/region_picker.py",
    "ui/widgets/relic_detail.py", "ui/widgets/reward_card.py",
    "ui/widgets/section.py", "ui/widgets/tables.py",
    "ui/workers/hotkey.py", "ui/workers/relic_trigger.py",
    "ui/overlay/client.py", "ui/overlay/drawing.py",
    "ui/overlay/helper.py", "ui/overlay/rewards.py",
    "wft/inventory/calibrate.py", "wft/market/reward_prices.py",
    "wft/readiness.py", "wft/relic/kept_pictures.py",
    "wft/relic/last_screen.py", "wft/relic/openings.py",
    "wft/relic/regions.py", "wft/relic/score.py", "wft/world/fissures.py",
    "ui/file_dialogs.py", "ui/geometry.py", "ui/notify.py", "ui/reset.py",
    "ui/scheduler.py", "ui/settings_io.py", "ui/theme.py",
    "ui/views/overlays_view.py", "ui/views/settings_view.py",
    "ui/views/whatsnew_dialog.py", "ui/widgets/dialog_size.py",
    "ui/widgets/mastery_import.py", "ui/widgets/picture_fetch.py",
    "ui/widgets/profile_import.py", "ui/workers/pick_click.py",
    "ui/workers/picture_fetch.py", "ui/workers/profile_fetch.py",
    "ui/workers/reference_update.py", "ui/workers/reward_lookup.py",
    "ui/workers/task.py", "ui/workers/update_check.py",
    "wft/capture/keys.py", "wft/capture/window.py", "wft/config.py",
    "wft/data/backup.py", "wft/data/build.py", "wft/data/pictures.py",
    "wft/data/reference.py", "wft/data/status.py", "wft/data/vaulted.py",
    "wft/gamelang.py", "wft/net.py", "wft/ocr/engine.py",
    "wft/profile/fetch.py", "wft/profile/mastery.py", "wft/startinfo.py",
    "wft/updatecheck.py", "wft/version.py", "wft/whatsnew.py",
    "ui/views/import_view.py", "ui/views/inventory_view.py",
    "ui/widgets/accepted_row.py", "ui/widgets/import_history.py",
    "ui/widgets/name_suggest.py", "ui/widgets/progress_cell.py",
    "ui/widgets/question_row.py", "ui/widgets/review_widget.py",
    "ui/widgets/thumbs.py", "ui/widgets/ticker.py",
    "ui/widgets/tile_view.py", "ui/widgets/words.py",
    "wft/data/localnames.py", "wft/data/survey.py",
    "wft/inventory/frames.py", "wft/inventory/grid.py",
    "wft/inventory/ocrpool.py", "wft/inventory/pagemodel.py",
    "wft/inventory/quantity.py", "wft/inventory/scan.py",
    "ui/views/collection_view.py", "ui/views/ducat_view.py",
    "ui/views/library_view.py", "ui/views/riven_view.py",
    "ui/views/trading_view.py", "ui/widgets/item_detail.py",
    "ui/widgets/market_lookup.py", "wft/trading.py", "wft/riven/prices.py",
    "wft/market/client.py", "wft/data/publicexport.py",
    "ui/overlay/looks.py", "ui/overlay/runtime.py",
]
#: Calls that show their arguments: Qt's and the interface's own helpers.
DISPLAY = frozenset({
    "QLabel", "QPushButton", "QCheckBox", "QRadioButton", "QGroupBox",
    "QAction", "QTableWidgetItem", "QListWidgetItem", "QTreeWidgetItem",
    "setText", "setToolTip", "setPlaceholderText", "setWindowTitle",
    "setStatusTip", "setTitle", "setSuffix", "setPrefix",
    "setSpecialValueText", "addItem", "addItems", "addTab", "setTabText",
    "setHorizontalHeaderLabels", "showMessage", "appendPlainText",
    "drawText", "plain", "open_file", "open_folder", "save_file",
    "Section", "FilterChips", "StepCard", "show_state", "simple_table",
    "_table", "set_status", "_say", "cancel", "_faint", "_empty", "_section",
    "_section_widget", "_briefing_card", "_set_check", "_show_verdict",
    "TilePicture", "ElidedLabel",
})
#: Objects all of whose methods show their arguments.
DIALOGS = frozenset({"QMessageBox", "QFileDialog", "QInputDialog"})
WORD = re.compile(r"[^\W\d_]{2,}")


def bare_texts(node):
    """The texts written out in an expression that reaches the screen."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, str) and WORD.search(TAG.sub("", node.value)):
            yield node.value
    elif isinstance(node, ast.JoinedStr):
        written = "".join(part.value for part in node.values
                          if isinstance(part, ast.Constant))
        if WORD.search(TAG.sub("", written)):
            yield written
        for part in node.values:
            if isinstance(part, ast.FormattedValue):
                yield from bare_texts(part.value)
    elif isinstance(node, ast.BinOp):
        yield from bare_texts(node.left)
        yield from bare_texts(node.right)
    elif isinstance(node, ast.BoolOp):
        for value in node.values:
            yield from bare_texts(value)
    elif isinstance(node, ast.IfExp):
        yield from bare_texts(node.body)
        yield from bare_texts(node.orelse)
    elif isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        for element in node.elts:
            yield from bare_texts(element)
    elif isinstance(node, (ast.ListComp, ast.GeneratorExp)):
        yield from bare_texts(node.elt)
    elif (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
          and node.func.attr in ("join", "format", "upper", "title",
                                 "capitalize")):
        yield from bare_texts(node.func.value)
        for argument in node.args:
            yield from bare_texts(argument)


def check_converted(paths=CONVERTED) -> None:
    for name in paths:
        source = (ROOT / name).read_text(encoding="utf-8")
        lines = source.splitlines()
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            called = (func.attr if isinstance(func, ast.Attribute)
                      else getattr(func, "id", ""))
            owner = (func.value.id if isinstance(func, ast.Attribute)
                     and isinstance(func.value, ast.Name) else "")
            if called not in DISPLAY and owner not in DIALOGS:
                continue
            if any("# i18n:" in line
                   for line in lines[node.lineno - 1:node.end_lineno]):
                continue
            # show_state's first argument is the state, a key.
            shown_from = 1 if called == "show_state" else 0
            for argument in [*node.args[shown_from:],
                             *(k.value for k in node.keywords)]:
                for text in bare_texts(argument):
                    problems.append(f"{name}:{argument.lineno}: text shown "
                                    f"without the catalogue: {text!r}")


def shape(text: str) -> tuple:
    """The placeholders and HTML tags of a text."""
    fields = sorted((field, spec or "", conversion or "")
                    for _literal, field, spec, conversion in string.Formatter().parse(text)
                    if field is not None)
    return fields, sorted(TAG.findall(text))


#: A word between straight double quotes, and a tag (whose quotes are syntax).
STRAIGHT_QUOTES = re.compile(r'"\w[^"]*"')
TAG = re.compile(r"<[^>]*>")


def check_table(found: dict) -> None:
    for kind, table in (("text", de.TEXTS), ("plural", de.PLURALS)):
        for key, german in table.items():
            if (kind, key) not in found:
                problems.append(f"German text without a source: {key!r}")
                continue
            where, english = found[(kind, key)]
            forms = (german,) if kind == "text" else german
            if not (isinstance(forms, tuple) and len(forms) == len(english)
                    and all(isinstance(f, str) and f for f in forms)):
                problems.append(f"{where}: the German forms of {key!r} are incomplete")
                continue
            # A text without values is shown as written, braces included.
            for source, target in zip(english, forms):
                try:
                    same = shape(source) == shape(target)
                except ValueError:
                    same = False
                check(same, f"{where}: placeholders or tags differ: {source!r} / {target!r}")
                # German quotes a word as „this“; 15 texts had kept the straight
                # marks of the English one. Inside a tag they are syntax.
                check(not STRAIGHT_QUOTES.search(TAG.sub("", target)),
                      f"{where}: straight quotation marks in German: {target!r}")
    # A key written twice in the table would silently keep the second.
    tree = ast.parse((ROOT / "wft" / "i18n" / "de.py").read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            seen = [ast.dump(key) for key in node.keys]
            for key in {k for k in seen if seen.count(k) > 1}:
                problems.append(f"wft/i18n/de.py: written twice: {key}")


def check_behaviour() -> None:
    saved = i18n.active()
    texts, plurals = dict(de.TEXTS), dict(de.PLURALS)
    de.TEXTS.update({"a {x} b": "A {x} B", ("menu", "open"): "Aufmachen",
                     "part": "Teil", "broken {x}": "kaputt {y}"})
    de.PLURALS[("{n} relic", "{n} relics")] = ("{n} Relikt", "{n} Relikte")
    try:
        built = i18n.msg("a {x} b", x=i18n.N_("part"))
        plural = i18n.msgn("{n} relic", "{n} relics", 2)
        joined = i18n.join(", ", [built, "data", plural])
        i18n.activate("en")
        check(built == "a part b" and i18n.shown(built) == "a part b", "english msg")
        check(i18n.shown(joined) == "a part b, data, 2 relics" == joined, "english join")
        check(i18n.tn("{n} relic", "{n} relics", 1) == "1 relic", "english singular")
        i18n.activate("de")
        check(str(built) == "a part b" and f"{built}" == "a part b",
              "a Text is not English as a string")
        check(i18n.shown(built) == "A Teil B", "shown() does not translate")
        check(i18n.shown(joined) == "A Teil B, data, 2 Relikte", "german join")
        check(i18n.t("open", context="menu") == "Aufmachen", "context")
        check(i18n.t("open") == "open", "a missing text is not the English one")
        check(i18n.t("broken {x}", x=1) == "broken 1", "a broken translation")
        check(i18n.tn("{n} relic", "{n} relics", 1) == "1 Relikt", "german singular")
        check(i18n.shown("part") == "part", "a plain string was translated")
        for other in (copy.deepcopy(built), pickle.loads(pickle.dumps(built))):
            check(i18n.shown(other) == "A Teil B" and other == built, "a copied Text")
    finally:
        i18n.activate(saved)
        for table, before in ((de.TEXTS, texts), (de.PLURALS, plurals)):
            table.clear()
            table.update(before)


def check_stored_lines() -> None:
    """The request log keeps its lines in English. The interface shows them in
    its own language, and a line no template made stays as it is."""
    from wft.data import pictures, reference
    from wft.profile import fetch

    def written() -> list:
        return [
            (reference, reference.success_text({"downloaded": 0})),
            (reference, reference.success_text({"downloaded": 1})),
            (reference, reference.success_text({"downloaded": 11})),
            (reference, reference.success_text(None)),
            (pictures, pictures.summary({"fetched": 12})),
            (pictures, pictures.summary({"fetched": 3, "gone": 2, "failed": 1})),
            (pictures, pictures.summary({"fetched": 3, "stopped": "HTTP 429"})),
            (pictures, pictures.summary({"fetched": 0, "cancelled": True})),
            (fetch, fetch.NO_ANSWER),
            (fetch, i18n.fill(fetch._APPLIED, count=5, names=i18n.fill(
                fetch._MORE, names="Rhino Prime, Mag Prime, Volt Prime", more=2))),
            (fetch, i18n.fill(fetch._COPY, time="2026-12-25 18:45",
                              message=i18n.fill(fetch._NOTHING, already=7, short=3))),
        ]

    saved = i18n.active()
    try:
        i18n.activate("en")
        english = [(module, str(line)) for module, line in written()]
        i18n.activate("de")
        check([(module, str(line)) for module, line in written()] == english,
              "a line for the request log is not English in a German interface")
        for module, stored in english:
            where = f"{module.__name__}: {stored!r}"
            i18n.activate("en")
            check(i18n.shown(module.recall(stored)) == stored,
                  f"read back in English, the line changed: {where}")
            i18n.activate("de")
            german = i18n.shown(module.recall(stored))
            check(german != stored, f"a stored line stays English: {where}")
            check(sorted(re.findall(r"\d+", german)) == sorted(re.findall(r"\d+", stored)),
                  f"the numbers of a stored line changed: {where} -> {german!r}")
            for kept in ("HTTP 429", "Rhino Prime, Mag Prime, Volt Prime"):
                check((kept in german) == (kept in stored),
                      f"{kept!r} of a stored line is lost: {german!r}")
        for foreign in ("URLError: timed out", "HTTP 503", ""):
            for module in (reference, pictures, fetch):
                check(i18n.shown(module.recall(foreign)) == foreign,
                      f"{module.__name__} changed a line it did not write: {foreign!r}")
    finally:
        i18n.activate(saved)


def check_choice() -> None:
    saved, released = dict(os.environ), i18n.RELEASED

    def environment(**values) -> None:
        for name in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE", i18n.ENVIRONMENT):
            os.environ.pop(name, None)
        os.environ.update(values)

    try:
        for values, expected in (({}, ""), ({"LANG": "de_DE.UTF-8"}, "de"),
                                 ({"LANG": "C.UTF-8", "LANGUAGE": "de"}, ""),
                                 ({"LANG": "en_US.UTF-8", "LANGUAGE": "de:en"}, "de"),
                                 ({"LANG": "de_DE", "LC_ALL": "fr_FR.UTF-8"}, "fr")):
            environment(**values)
            check(i18n.system_language() == expected,
                  f"system language of {values}: {i18n.system_language()!r}")
        environment(LANG="de_DE.UTF-8")
        i18n.RELEASED = ("en",)
        for setting in ("auto", "de", "en", None, "xx"):
            check(i18n.resolve(setting) == "en", f"{setting!r} is not locked to English")
        i18n.RELEASED = ("en", "de")
        check(i18n.resolve("auto") == "de" and i18n.resolve("en") == "en",
              "the released German is not chosen")
        i18n.RELEASED = released
        check("de" in i18n.RELEASED, "German is not released")
        check_settings_of_a_start(environment)
        environment(**{i18n.ENVIRONMENT: "de"})
        check(i18n.resolve("en") == "de", "the variable does not win")

        from wft import gamelang

        class Silent:
            def get(self, _key, default=None):
                return default

            def path(self, _key):
                return ROOT / "no such log"

        environment(LANG="de_DE.UTF-8")
        check(gamelang.current(Silent()).code == "de",
              "the game's language does not fall back to the system's")
        environment(LANG="xx_XX.UTF-8")
        check(gamelang.current(Silent()) ==
              gamelang.Detected("en", "default, the game log cannot be read"),
              "an unknown system language is not English")
    finally:
        i18n.RELEASED = released
        os.environ.clear()
        os.environ.update(saved)


def check_settings_of_a_start(environment) -> None:
    """Whatever a configuration holds under `interface.language` - nothing, as
    an old one does, or nonsense - a start gets a language."""
    from wft import uilang

    class Held:
        def __init__(self, *value):
            self.value = value

        def get(self, _key, default=None):
            return self.value[0] if self.value else default

    before = i18n.active()
    try:
        for locale, system in (("de_DE.UTF-8", "de"), ("en_US.UTF-8", "en"),
                               ("fr_FR.UTF-8", "en"), ("C", "en")):
            environment(LANG=locale)
            for held, want in ((Held(), system), (Held("auto"), system),
                               (Held(None), system), (Held(""), system),
                               (Held(5), system), (Held("klingon"), system),
                               (Held("en"), "en"), (Held("de"), "de"),
                               (Held(" DE "), "de")):
                got = i18n.configure(held)
                check(got == want,
                      f"{held.value} on {locale}: {got!r}, not {want!r}")
                check(uilang.chosen(held) in uilang.SETTINGS,
                      f"{held.value} is not one of the settings in Settings")
                check(str(uilang.current(held)).startswith(i18n.NAMES[want] + " ("),
                      f"{held.value} on {locale} is described as "
                      f"{uilang.current(held)!r}")
        environment(LANG="en_US.UTF-8", **{i18n.ENVIRONMENT: "de"})
        check("variable" in uilang.current(Held("en")),
              "the description does not say that the variable decides")
    finally:
        i18n.activate(before)


def check_numbers_months_and_errors() -> None:
    """What the code writes into a sentence follows the interface language:
    the thousands point, the month and a network error. English stays what it
    was, whatever the system's locale."""
    import datetime
    import locale

    from ui.views.riven_view import _day
    from wft import net
    from wft.market import reward_prices

    saved = i18n.active()
    system = locale.setlocale(locale.LC_TIME)
    try:
        try:
            locale.setlocale(locale.LC_TIME, "de_DE.UTF-8")
        except locale.Error:
            print("SKIPPED: no de_DE locale for the month names")
        price = reward_prices._text(
            reward_prices.RewardPrice(reward_prices.PRICED, 1200))
        number = i18n.grouped(4585)
        too_large = net._too_large(1500)
        english = "the answer is larger than 1500 bytes"

        i18n.activate("en")
        check(i18n.shown(price) == "platinum: 1200", f"price: {price!r} en")
        check(i18n.shown(number) == "4585", "a number got a point in English")
        check(_day(datetime.date(2026, 12, 14)) == "Dec 14",
              f"month in English: {_day(datetime.date(2026, 12, 14))!r}")
        check(i18n.shown(i18n.error_text(too_large)) == english,
              "the error changed in English")
        check(i18n.shown(i18n.quoted("x")) == "'x'", "quotes changed in English")

        i18n.activate("de")
        check(i18n.shown(price) == "Platinum: 1.200",
              f"price without the point: {i18n.shown(price)!r}")
        check(str(price) == "platinum: 1200", "the price is not English as str")
        check(i18n.shown(number) == "4.585" and str(number) == "4585",
              f"grouped number: {i18n.shown(number)!r}")
        check(_day(datetime.date(2026, 3, 1)).startswith("1. M\u00e4r"),
              f"month in German: {_day(datetime.date(2026, 3, 1))!r}")
        german = i18n.shown(i18n.error_text(too_large))
        check(german != english and "1.500" in german,
              f"the error stays English or has no point: {german!r}")
        check(str(too_large) == english, "the error is not English as str")
        check(i18n.shown(i18n.quoted("x")) == "\u201ex\u201c",
              f"quotes: {i18n.shown(i18n.quoted('x'))!r}")
    finally:
        locale.setlocale(locale.LC_TIME, system)
        i18n.activate(saved)


def written_dates(source: str):
    """The lines of `source` that write a date as "YYYY-MM-DD" themselves."""
    lines = source.splitlines()
    for node in ast.walk(ast.parse(source)):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "strftime"):
            specs = node.args
        elif isinstance(node, ast.FormattedValue) and node.format_spec:
            specs = node.format_spec.values
        else:
            continue
        if (any(isinstance(spec, ast.Constant) and "%Y-%m-%d" in str(spec.value)
                for spec in specs)
                and not any("# i18n:" in line
                            for line in lines[node.lineno - 1:node.end_lineno])):
            yield node.lineno


def check_dates() -> None:
    """A date is written by the interface's `dated`, in its language's order."""
    check(list(written_dates('a = d.strftime("%Y-%m-%d %H:%M")\n'
                             'b = f"{d:%Y-%m-%d}.csv"\n'
                             'c = f"{d:%Y-%m-%d}.csv"  # i18n: a file name\n'))
          == [1, 2], "the guard misses a date written past `dated`")
    for path in sorted((ROOT / "ui").rglob("*.py")):
        for line in written_dates(path.read_text(encoding="utf-8")):
            problems.append(f"{path.relative_to(ROOT)}:{line}: a date written "
                            "without `dated`")

    from wft.profile import fetch

    day = datetime.date(2026, 10, 4)
    moment = datetime.datetime(2026, 10, 4, 7, 5, 9)
    cases = (
        (i18n.dated(day), "2026-10-04", "04.10.2026"),
        (i18n.dated(moment), "2026-10-04", "04.10.2026"),
        (i18n.dated(moment, time=True), "2026-10-04 07:05", "04.10.2026 07:05"),
        (i18n.dated("2026-10-04"), "2026-10-04", "04.10.2026"),
        (i18n.dated("2026-10-04 07:05:09"), "2026-10-04 07:05:09",
         "04.10.2026 07:05"),
        (i18n.dated("2026-10-04 07:05 UTC"), "2026-10-04 07:05 UTC",
         "04.10.2026 07:05 UTC"),
        (i18n.dated("date unknown"), "date unknown", "date unknown"),
        (i18n.dated("2026-10-04.csv"), "2026-10-04.csv", "2026-10-04.csv"),
    )
    saved = i18n.active()
    try:
        for value, english, german in cases:
            check(str(value) == english, f"a date as str: {value!r} / {english!r}")
            i18n.activate("en")
            check(i18n.shown(value) == english, f"a date in English: {english!r}")
            i18n.activate("de")
            check(i18n.shown(value) == german,
                  f"a date in German: {i18n.shown(value)!r} / {german!r}")
        stored = str(i18n.fill(fetch._OLD, time="2026-10-04 07:05"))
        i18n.activate("en")
        check(i18n.shown(fetch.recall(stored)) == stored,
              "a stored line with a date changed in English")
        i18n.activate("de")
        german = i18n.shown(fetch.recall(stored))
        check("04.10.2026 07:05" in german and "2026-10-04" not in german,
              f"the date of a stored line stays: {german!r}")
    finally:
        i18n.activate(saved)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    found: dict = {}
    for path in sources():
        keys_of(path, found, problems)
    check_table(found)
    check_converted()
    check_behaviour()
    check_stored_lines()
    check_choice()
    check_numbers_months_and_errors()
    check_dates()
    tables = {"text": de.TEXTS, "plural": de.PLURALS}
    missing = [(where, key) for (kind, key), (where, _english) in found.items()
               if key not in tables[kind]]
    print(f"{len(found) - len(missing)} of {len(found)} texts have a German one")
    if "--missing" in argv:
        below = argv[argv.index("--missing") + 1:]
        for where, key in sorted(missing, key=lambda pair: pair[0]):
            if not below or where.startswith(tuple(below)):
                print(f"  {where}: {key!r}")
    if missing and "de" in i18n.RELEASED:
        problems.append(f"German is released and {len(missing)} text(s) have none")
    for problem in problems:
        print(f"FAIL {problem}")
    print("ok" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
