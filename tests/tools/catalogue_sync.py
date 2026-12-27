#!/usr/bin/env python3
"""Bring the catalogues of the interface languages up to the source.

A text of the interface that is new or reworded needs an entry in every
catalogue under `wft/i18n/`. The German one is written by hand with the change;
this script carries the change to the others in two steps, so that nobody
types a key:

    catalogue_sync.py todo FOLDER
        writes FOLDER/todo-<code>.json for every language whose catalogue lacks
        entries the German one has. Per entry: the key, the English forms, the
        German reading, the place in the source, how many forms the language
        wants, the entries the catalogue no longer needs that read alike (old
        wording with its translation, as a base) and "value": null.

    catalogue_sync.py apply FOLDER CODE [--write]
        reads FOLDER/todo-<code>.json with every "value" filled in (a string, or
        a list of forms for a plural), checks placeholders, tags, quotation
        marks and the number of forms, removes the entries the German catalogue
        no longer has and appends the new ones. Without --write it only checks.
        Run again after a correction, it replaces what it wrote before.

`tests/test_i18n.py` is the judge afterwards: it holds every catalogue against
the source.
"""
from __future__ import annotations

import ast
import difflib
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from wft import i18n  # noqa: E402

REFERENCE = "de"
HEADER = "    # -- added by tests/tools/catalogue_sync.py " + "-" * 31
PLACEHOLDER = re.compile(r"\{[^{}]*\}")
TAG = re.compile(r"<[^>]*>")


def path_of(code: str) -> pathlib.Path:
    return ROOT / "wft" / "i18n" / f"{code}.py"


def load(code: str):
    spec = importlib.util.spec_from_file_location(f"catalogue_{code}", path_of(code))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def others() -> list[str]:
    return [code for code in i18n.LANGUAGES
            if code not in (i18n.DEFAULT, REFERENCE) and path_of(code).is_file()]


def forms_of(key) -> list[str]:
    return [key] if isinstance(key, str) else list(key)


def todo(folder: pathlib.Path) -> int:
    import test_i18n

    found: dict = {}
    for path in test_i18n.sources():
        test_i18n.keys_of(path, found, [])
    reference = load(REFERENCE)
    folder.mkdir(parents=True, exist_ok=True)
    for code in others():
        catalogue, entries = load(code), []
        for part, kind in (("TEXTS", "text"), ("PLURALS", "plural")):
            want, have = getattr(reference, part), getattr(catalogue, part)
            stale = {key: value for key, value in have.items() if key not in want}

            def alike(old, new) -> float:
                return difflib.SequenceMatcher(
                    None, " | ".join(forms_of(old)), " | ".join(forms_of(new))).ratio()

            for key, german in want.items():
                if key in have:
                    continue
                where, english = found.get((kind, key), ("?", ()))
                close = sorted(stale, key=lambda old: -alike(old, key))[:2]
                entries.append({
                    "key": repr(key), "kind": kind, "used_in": str(where),
                    "english": list(english) or forms_of(key), "german": german,
                    "forms_wanted": (1 if kind == "text"
                                     else i18n.DESCRIPTIONS[code].forms),
                    "no_longer_used": [
                        {"old_english": forms_of(old), "old_translation": stale[old]}
                        for old in close if alike(old, key) >= 0.45],
                    "value": None})
        target = folder / f"todo-{code}.json"
        if entries:
            target.write_text(json.dumps(entries, ensure_ascii=False, indent=1))
        print(f"{code}: {len(entries)} entries" + (f" -> {target}" if entries else ""))
    return 0


def faults(entry: dict, forms: list[str]) -> list[str]:
    """What is wrong with the forms of one entry, in words."""
    english, name, out = entry["english"], entry["key"][:70], []
    for index, form in enumerate(forms):
        source = english[-1] if index else english[0]
        have = sorted(PLACEHOLDER.findall(form))
        if entry["kind"] == "plural":
            fits = have in (sorted(PLACEHOLDER.findall(english[0])),
                            sorted(PLACEHOLDER.findall(english[-1])))
        else:
            fits = have == sorted(PLACEHOLDER.findall(source))
        if not fits:
            out.append(f"placeholders differ ({' '.join(have)}): {name}")
        if "<" in source and sorted(TAG.findall(form)) != sorted(TAG.findall(source)):
            out.append(f"tags differ: {name}")
        if '"' in form and not TAG.search(form):
            out.append(f"straight double quote in {form[:60]!r}")
        if (form.startswith(" ") != source.startswith(" ")
                or form.endswith(" ") != source.endswith(" ")
                or form.endswith("\n") != source.endswith("\n")):
            out.append(f"a space or line break at an end differs: {name}")
        if source.endswith("...") != form.endswith("..."):
            out.append(f"three dots at the end differ: {name}")
    return out


def block(entries: dict, with_header: bool) -> list[str]:
    lines = [HEADER] if with_header else []
    for key, value in entries.items():
        lines.append(f"    {key!r}:")
        if isinstance(value, tuple):
            lines.append("        (" + ",\n         ".join(repr(v) for v in value) + "),")
        else:
            lines.append(f"        {value!r},")
    return lines


def apply(folder: pathlib.Path, code: str, write: bool) -> int:
    reference, catalogue = load(REFERENCE), load(code)
    language = i18n.DESCRIPTIONS[code]
    new: dict = {"TEXTS": {}, "PLURALS": {}}
    wrong: list[str] = []
    for entry in json.loads((folder / f"todo-{code}.json").read_text()):
        key = ast.literal_eval(entry["key"])
        value = entry["value"]
        if entry["kind"] == "text":
            if not (isinstance(value, str) and value):
                wrong.append(f"a text needs one string: {entry['key'][:70]}")
                continue
            forms = [value]
        else:
            if not (isinstance(value, list) and len(value) == language.forms
                    and all(isinstance(form, str) and form for form in value)):
                wrong.append(f"a plural needs {language.forms} forms: {entry['key'][:70]}")
                continue
            forms, value = value, tuple(value)
        wrong.extend(faults(entry, forms))
        new["TEXTS" if entry["kind"] == "text" else "PLURALS"][key] = value
    if wrong:
        print(f"{len(wrong)} fault(s):")
        print("\n".join("  " + line for line in wrong))
        return 1

    path = path_of(code)
    lines = path.read_text().split("\n")
    drop, ends = set(), {}
    for node in ast.parse("\n".join(lines)).body:
        target = (node.target.id if isinstance(node, ast.AnnAssign)
                  else node.targets[0].id if isinstance(node, ast.Assign) else None)
        if target not in new:
            continue
        want = getattr(reference, target)
        ends[target] = node.value.end_lineno
        for key_node, value_node in zip(node.value.keys, node.value.values):
            key = ast.literal_eval(key_node)
            if key in want and key not in new[target]:
                continue
            first, last = key_node.lineno, value_node.end_lineno
            if (lines[first - 1][:key_node.col_offset].strip()
                    or lines[last - 1][value_node.end_col_offset:].strip() not in (",", "")):
                print(f"an entry does not sit on lines of its own: {key!r}")
                return 1
            drop.update(range(first, last + 1))
    result = []
    for number, line in enumerate(lines, start=1):
        for target, end in ends.items():
            if number == end and new[target]:
                result.extend(block(new[target], HEADER not in lines))
        if number not in drop:
            result.append(line)
    text = "\n".join(result)
    scope: dict = {}
    exec(compile(text, str(path), "exec"), scope)  # noqa: S102 - our own catalogue
    for target in new:
        expected = {key: value for key, value in getattr(catalogue, target).items()
                    if key in getattr(reference, target)}
        expected.update(new[target])
        if scope[target] != expected:
            print(f"{target}: the rewritten catalogue does not hold what it should")
            return 1
        missing = [key for key in getattr(reference, target) if key not in scope[target]]
        print(f"{target}: {len(scope[target])} entries, {len(new[target])} written, "
              f"{len(missing)} still missing")
    if write:
        path.write_text(text)
        print(f"written {path}")
    else:
        print("checked only; add --write to write the catalogue")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[0] == "todo":
        return todo(pathlib.Path(argv[1]))
    if len(argv) >= 3 and argv[0] == "apply" and argv[2] in others():
        return apply(pathlib.Path(argv[1]), argv[2], "--write" in argv[3:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
