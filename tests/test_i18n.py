#!/usr/bin/env python3
"""The interface's texts (`wft.i18n`): every key is written out in the source,
no language's catalogue holds a text the source no longer has, its placeholders,
HTML tags, plural forms and quotation marks are right, the files already
converted show no text past the catalogue, and the catalogue behaves.

    python3 tests/test_i18n.py                  the checks
    python3 tests/test_i18n.py --missing [PATH] also list the texts a catalogue
                                                lacks, of the files below PATH

While a language is not released (`i18n.RELEASED`), a text without one of its
own is counted and not a failure, and it may have no catalogue at all.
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

from wft import guide, i18n  # noqa: E402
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
#: The quotation marks a language may set a word in.
QUOTE_MARKS = frozenset("\u201e\u201c\u201d\u00ab\u00bb")
#: Languages whose two plural forms may read the same, so that the first one
#: holds `{n}` where the English singular writes the 1 out.
SAME_FORMS = ("tr",)
#: The language with a guide of its own; every other names the English one.
OWN_GUIDE = ("de",)


def translations() -> list[str]:
    return [code for code in i18n.LANGUAGES if code != i18n.DEFAULT]


def same_shape(source: str, target: str) -> bool:
    try:
        return shape(source) == shape(target)
    except ValueError:
        return False


def english_of(code: str, index: int, forms: tuple, english: tuple) -> str:
    """The English form a translated form has to agree with."""
    if index:
        return english[-1]
    language = i18n.DESCRIPTIONS[code]
    # A first form that also counts other numbers than 1 must name the number.
    if len(english) == 2 and any(language.plural(n) == 0 for n in (0, 2, 21, 101)):
        return english[1]
    if (code in SAME_FORMS and len(forms) == 2 and forms[0] == forms[1]
            and same_shape(english[1], forms[0])):
        return english[1]
    return english[0]


def check_no_terminal_commands(found: dict) -> None:
    """A first-time user is sent to a button, not to a command."""
    for where, english in found.values():
        for text in english:
            check(not re.search(r"\bwf (doctor|windows)\b", text),
                  f"{where}: names a terminal command: {text!r}")


def check_table(found: dict, code: str) -> None:
    language = i18n.DESCRIPTIONS[code]
    path = ROOT / "wft" / "i18n" / f"{code}.py"
    if not path.is_file():
        check(code not in i18n.RELEASED, f"{language.name} is released and has no catalogue")
        return
    texts, plurals = i18n.catalogue(code)
    opening, closing = (mark.strip() for mark in language.quotes)
    for kind, table in (("text", texts), ("plural", plurals)):
        for key, translated in table.items():
            if (kind, key) not in found:
                problems.append(f"{code}: text without a source: {key!r}")
                continue
            where, english = found[(kind, key)]
            forms = (translated,) if kind == "text" else translated
            wanted = 1 if kind == "text" else language.forms
            if not (isinstance(forms, tuple) and len(forms) == wanted
                    and all(isinstance(f, str) and f for f in forms)):
                problems.append(f"{where}: the {code} forms of {key!r} are incomplete")
                continue
            # A text without values is shown as written, braces included.
            for index, target in enumerate(forms):
                source = english_of(code, index, forms, english)
                check(same_shape(source, target),
                      f"{where}: placeholders or tags differ ({code}): "
                      f"{source!r} / {target!r}")
                # German quotes a word as „this“; 15 texts had kept the straight
                # marks of the English one. Inside a tag they are syntax.
                bare = TAG.sub("", target)
                check(not STRAIGHT_QUOTES.search(bare),
                      f"{where}: straight quotation marks ({code}): {target!r}")
                foreign = (QUOTE_MARKS & set(bare)) - {opening, closing} - set(source)
                check(not foreign,
                      f"{where}: quotation marks of another language ({code}): {target!r}")
                if opening == "\u00ab":
                    check(bare.count("\u00ab") == bare.count("\u00ab\u00a0")
                          and bare.count("\u00bb") == bare.count("\u00a0\u00bb"),
                          f"{where}: no protected space inside the marks: {target!r}")
    if code not in OWN_GUIDE:
        for name in (guide.PDF, guide.SOURCE, guide.UPDATE_CHAPTER):
            key = str(name)
            check(texts.get(key, key) == key,
                  f"{code}: {key!r} names the English guide and stays as it is")
    # A key written twice in the table would silently keep the second.
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            seen = [ast.dump(key) for key in node.keys]
            for key in {k for k in seen if seen.count(k) > 1}:
                problems.append(f"wft/i18n/{code}.py: written twice: {key}")


def check_descriptions() -> None:
    """Each language's plural rule, numbers, date and quotation marks."""
    numbers = (0, 1, 2, 5, 12, 21, 22, 25, 101)
    one = (1, 0, 1, 1, 1, 1, 1, 1, 1)
    plural = {"en": one, "de": one, "es": one, "it": one, "pt": one, "tr": one,
              "fr": (0, 0, 1, 1, 1, 1, 1, 1, 1),
              "pl": (2, 0, 1, 2, 2, 2, 1, 2, 2)}
    #: figure, grouped, placeholder, date with its time, quoted
    written = {
        "en": ("1,234.5", "4585", "4585", "2026-10-14 12:00", "'x'"),
        "de": ("1.234,5", "4.585", "4.585", "14.10.2026 12:00", "\u201ex\u201c"),
        "fr": ("1\u202f234,5", "4\u202f585", "4\u202f585", "14/10/2026 12:00",
               "\u00ab\u00a0x\u00a0\u00bb"),
        "es": ("1.234,5", "4.585", "4.585", "14/10/2026 12:00", "\u201cx\u201d"),
        "it": ("1.234,5", "4.585", "4.585", "14/10/2026 12:00", "\u201cx\u201d"),
        "pt": ("1.234,5", "4.585", "4.585", "14/10/2026 12:00", "\u201cx\u201d"),
        "pl": ("1\u00a0234,5", "4\u00a0585", "4\u00a0585", "14.10.2026 12:00",
               "\u201ex\u201d"),
        "tr": ("1.234,5", "4.585", "4.585", "14.10.2026 12:00", "\u201cx\u201d"),
    }
    check(set(plural) == set(written) == set(i18n.LANGUAGES),
          "a language without its expected forms here")
    saved = i18n.active()
    try:
        for code, language in i18n.DESCRIPTIONS.items():
            got = tuple(language.plural(n) for n in numbers)
            check(got == plural.get(code), f"plural rule of {code}: {got}")
            check(set(got) <= set(range(language.forms)), f"plural forms of {code}")
            i18n.activate(code)
            got = tuple(str(i18n.shown(x)) for x in (
                i18n.figure(1234.5, ",.1f"), i18n.grouped(4585),
                i18n.msg("{untranslated}", untranslated=4585),
                i18n.dated("2026-10-14 12:00"), i18n.quoted("x")))
            check(got == written.get(code), f"numbers, date or quotes of {code}: {got}")
            wanted = "KOLEKS\u0130YON ILIK" if code == "tr" else "KOLEKSIYON ILIK"
            got = i18n.capitals("Koleksiyon \u0131l\u0131k")
            check(got == wanted, f"capitals of {code}: {got}")
            # What the theme sets in capitals itself gets only the letters
            # that would go wrong there; the theme's capitals do the rest.
            before = i18n.before_capitals("Koleksiyon \u0131l\u0131k")
            check(before == ("Koleks\u0130yon IlIk" if code == "tr"
                             else "Koleksiyon \u0131l\u0131k")
                  and (code != "tr" or before.upper() == wanted),
                  f"before the theme's capitals in {code}: {before}")
    finally:
        i18n.activate(saved)


def check_headings_in_capitals() -> None:
    """The theme sets three kinds of text in capitals (`text-transform`), and
    Qt's capital of i has no dot. Every label of those kinds and every table
    heading gets its text through `before_capitals`, so Turkish reads right."""
    theme = (ROOT / "ui" / "theme.py").read_text()
    kinds = [block.split(" {{")[0].strip().splitlines()[-1]
             for block in theme.split("}}\n")
             if "text-transform: uppercase" in block]
    check(sorted(kinds) == ["QHeaderView::section", "QLabel#SectionHeader",
                            "QLabel#StatCaption"],
          f"the theme sets other texts in capitals than the test knows: {kinds}")
    tables = (ROOT / "ui" / "widgets" / "tables.py").read_text()
    check("[before_capitals(label) for label in labels]" in tables,
          "table headings do not go through before_capitals")
    for path in sorted((ROOT / "ui").rglob("*.py")):
        # A caption there is a name or a reading of the game: its own letters.
        if path.name == "tile_view.py":
            continue
        lines = path.read_text().splitlines()
        for number, line in enumerate(lines):
            found = re.search(r'(\w+)\.setObjectName\("(SectionHeader|StatCaption)"\)', line)
            if not found:
                continue
            written = " ".join(lines[max(0, number - 8):number])
            made = written.rfind(f"{found.group(1)} = QLabel(")
            check(made >= 0 and "before_capitals(" in written[max(0, made - 200):],
                  f"{path.relative_to(ROOT)}:{number + 1}: a heading the theme "
                  "sets in capitals without before_capitals")


def check_without_catalogue() -> None:
    """The variable selects any language, released or in the making, and a
    text its catalogue lacks is the English one."""
    saved, before = i18n.active(), os.environ.get(i18n.ENVIRONMENT)
    try:
        for code in i18n.LANGUAGES:
            if code == i18n.DEFAULT:
                continue
            os.environ[i18n.ENVIRONMENT] = code
            check(i18n.resolve("en") == code, f"the variable does not select {code}")
            i18n.activate(code)
            check(i18n.t("no such {x}", x="text") == "no such text",
                  f"{code}: a missing text is not the English one")
            check(i18n.tn("no {n}", "none {n}", 1) == "no 1",
                  f"{code}: a missing singular is not the English one")
    finally:
        os.environ[i18n.ENVIRONMENT] = before or i18n.DEFAULT
        i18n.activate(saved)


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
        check(i18n.RELEASED == i18n.LANGUAGES,
              f"not every language is released: {i18n.RELEASED}")
        environment(LANG="tr_TR.UTF-8")
        check(i18n.resolve("auto") == "tr" and i18n.resolve("pl") == "pl",
              "a released language is not chosen by the system or the setting")
        environment(LANG="de_DE.UTF-8")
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
                               ("fr_FR.UTF-8", "fr"), ("pt_BR.UTF-8", "pt"),
                               ("ja_JP.UTF-8", "en"), ("C", "en")):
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
    for code in translations():
        check_table(found, code)
    check_no_terminal_commands(found)
    check_descriptions()
    check_headings_in_capitals()
    check_without_catalogue()
    check_converted()
    check_behaviour()
    check_stored_lines()
    check_choice()
    check_numbers_months_and_errors()
    check_dates()
    for code in translations():
        if code not in i18n.RELEASED and not (ROOT / "wft" / "i18n" / f"{code}.py").is_file():
            continue
        texts, plurals = i18n.catalogue(code)
        tables = {"text": texts, "plural": plurals}
        missing = [(where, key) for (kind, key), (where, _english) in found.items()
                   if key not in tables[kind]]
        name = "German" if code == "de" else i18n.NAMES[code]
        print(f"{len(found) - len(missing)} of {len(found)} texts have a {name} one")
        if "--missing" in argv:
            below = argv[argv.index("--missing") + 1:]
            for where, key in sorted(missing, key=lambda pair: pair[0]):
                if not below or where.startswith(tuple(below)):
                    print(f"  {where}: {key!r}")
        if missing and code in i18n.RELEASED:
            problems.append(f"{name} is released and {len(missing)} text(s) have none")
    for problem in problems:
        print(f"FAIL {problem}")
    print("ok" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
