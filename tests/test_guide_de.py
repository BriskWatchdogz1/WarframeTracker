#!/usr/bin/env python3
"""The German guide and patch notes against the English ones: the same
structure, pictures and commands, every name of the interface as the German
interface shows it, and the same versions and line counts in the two lists of
releases. The installer's messages the German guide quotes are those of
install-texts.de.sh, and the guide chapter and file the interface names exist
in both languages.

    python3 tests/test_guide_de.py
"""
from __future__ import annotations

import collections
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pin_language  # noqa: E402,F401  the interface in English

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from wft import guide, i18n  # noqa: E402
from wft.i18n import de  # noqa: E402

#: The installer's questions the German guide quotes, by their English format:
#: those it prints with their choices, and those it may name without them.
WITH_CHOICES = ("Add %s to the input group now? [y/N] ",
                "Start Warframe Tracker now? [Y/n] ")
QUOTED = WITH_CHOICES + (
    "It is running. Close it now? [Y/n] ",
    "Move it to the trash and put this version in its place? [Y/n] ")
#: Other messages it quotes, up to the first full stop or colon.
QUOTED_IN_PART = ("pacman not found. Install these packages with your package "
                  "manager, then run this again:", "WARNING: %s")

#: English code block -> why the German guide's differs (output of the
#: interface, shown in German there). Every other block is equal byte for byte.
CODE_MAY_DIFFER: dict[str, str] = {}
#: English bold name that is a text of the interface but means something else
#: in the guide -> why the German guide does not carry the catalogue's text.
BOLD_MAY_DIFFER: dict[str, str] = {}

PICTURE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
BOLD = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)

problems: list[str] = []


def check(condition: bool, label: str) -> None:
    if not condition:
        problems.append(label)


def parts(text: str) -> tuple[list, list, list, str]:
    """(heading levels, code blocks, rows per table, the text outside code)."""
    headings, blocks, tables, prose = [], [], [], []
    block = None
    indented: list[str] = []
    previous = ""
    rows = 0
    for line in text.splitlines() + [""]:
        if block is not None:
            if line.strip().startswith("```"):
                blocks.append("\n".join(block))
                block = None
            else:
                block.append(line)
            continue
        if indented or not previous.strip():
            if line.startswith(" " * 8) and line.strip():
                indented.append(line)
                previous = line
                continue
        if indented:
            blocks.append("\n".join(indented))
            indented = []
        previous = line
        if line.strip().startswith("```"):
            block = []
            continue
        if line.startswith("|"):
            rows += 1
        elif rows:
            tables.append(rows)
            rows = 0
        if line.startswith("#"):
            headings.append(len(line) - len(line.lstrip("#")))
        prose.append(line)
    return headings, blocks, tables, "\n".join(prose)


def bold_names(prose: str) -> list[str]:
    return [" ".join(found.split())
            for paragraph in re.split(r"\n\s*\n", prose)
            for found in BOLD.findall(paragraph)]


def check_guide() -> None:
    english = parts((ROOT / "docs" / "GUIDE.md").read_text(encoding="utf-8"))
    german = parts((ROOT / "docs" / "GUIDE.de.md").read_text(encoding="utf-8"))
    check(english[0] == german[0],
          f"headings differ: levels {english[0]} in English, {german[0]} in German")

    pictures = [PICTURE.findall(english[3]), PICTURE.findall(german[3])]
    wanted = [re.sub(r"^guide/", "guide-de/", name) for name in pictures[0]]
    check(wanted == pictures[1],
          f"pictures differ: expected {wanted}, the German guide has {pictures[1]}")

    check(len(english[1]) == len(german[1]),
          f"{len(english[1])} code blocks in English, {len(german[1])} in German")
    for ours, theirs in zip(english[1], german[1]):
        check(ours == theirs or ours in CODE_MAY_DIFFER,
              f"code block differs: {ours!r} / {theirs!r}")

    check(english[2] == german[2],
          f"table rows differ: {english[2]} in English, {german[2]} in German")

    texts = {key: value for key, value in de.TEXTS.items() if isinstance(key, str)}
    wanted_bold: collections.Counter = collections.Counter()
    for name in bold_names(english[3]):
        key, end = name, ""
        if key not in texts and key[-1:] in (".", ":"):
            key, end = key[:-1], key[-1]
        if key in texts and name not in BOLD_MAY_DIFFER:
            wanted_bold[texts[key] + end] += 1
    have = collections.Counter(bold_names(german[3]))
    check(sum(wanted_bold.values()) > 100,
          f"only {sum(wanted_bold.values())} bold names of the interface were found")
    for name, count in wanted_bold.items():
        check(have[name] >= count,
              f"the German guide has **{name}** {have[name]} times, needs {count}")


def releases(name: str) -> list[tuple[str, int]]:
    data = tomllib.loads((ROOT / "wft" / name).read_text(encoding="utf-8"))
    return [(row["version"], len(row["lines"])) for row in data["release"]]


def sections(name: str) -> list[tuple[str, int]]:
    """Every '## ' heading of a patch notes file with its number of entries."""
    found: list[list] = []
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            found.append([line, 0])
        elif line.startswith("- ") and found:
            found[-1][1] += 1
    return [(heading, count) for heading, count in found]


def check_release_lists() -> None:
    english, german = releases("whatsnew.toml"), releases("whatsnew.de.toml")
    check(english == german,
          f"(version, lines) differ: {english} in whatsnew.toml, {german} in "
          "whatsnew.de.toml")
    english, german = sections("PATCHNOTES.md"), sections("PATCHNOTES.de.md")
    check(english == german,
          f"(heading, entries) differ: {english} in PATCHNOTES.md, {german} in "
          "PATCHNOTES.de.md")


def installer_texts() -> dict:
    done = subprocess.run(
        ["bash", "-c", 'declare -A DE_TEXTS=() DE_DESKTOP=(); . "$1"; '
         'for k in "${!DE_TEXTS[@]}"; do printf "%s\\0%s\\0" "$k" "${DE_TEXTS[$k]}"; done',
         "-", str(ROOT / "install-texts.de.sh")], capture_output=True, text=True,
        check=True)
    fields = done.stdout.split("\0")[:-1]
    return dict(zip(fields[0::2], fields[1::2]))


def unquoted(guide_text: str, table: dict) -> list[str]:
    """The installer's messages the guide should quote and does not."""
    flat = " ".join(guide_text.replace("*", "").split())
    missing = []
    for key in QUOTED:
        # The name before the group question is the reader's.
        german = table.get(key, "").replace("%s ", "").strip()
        wanted = german if key in WITH_CHOICES else re.sub(r" \[./.\]$", "", german)
        if not wanted or wanted not in flat:
            missing.append(wanted or key)
    for key in QUOTED_IN_PART:
        part = re.split(r"[.:]", table.get(key, key))[0]
        if part not in flat:
            missing.append(part)
    return missing


def check_installer_quotes() -> None:
    text = (ROOT / "docs" / "GUIDE.de.md").read_text(encoding="utf-8")
    table = installer_texts()
    missing = unquoted(text, table)
    check(not missing, f"the German guide does not quote the installer's {missing}")
    # Counter-check: each reworded question in the table is noticed.
    for key in QUOTED:
        changed = dict(table, **{key: "X " + table.get(key, "").replace("%s ", "%s X ")})
        check(len(unquoted(text, changed)) == 1,
              f"a reworded installer question goes unnoticed: {key!r}")


def missing_chapter(chapter: str, source: str) -> bool:
    """Whether the guide `source` has no chapter headed `chapter`."""
    text = (ROOT / source).read_text(encoding="utf-8")
    return f"## {chapter}" not in text.splitlines()


def check_named_chapter() -> None:
    """The chapter and the files `wft.guide` names, in each language."""
    before = i18n.active()
    for language, pdf_wanted in (("en", "GUIDE.pdf"), ("de", "GUIDE.de.pdf")):
        i18n.activate(language)
        chapter, source, pdf = (str(i18n.shown(x)) for x in
                                (guide.UPDATE_CHAPTER, guide.SOURCE, guide.PDF))
        check(not missing_chapter(chapter, source),
              f"{source} has no chapter {chapter!r}, which the interface names")
        check(missing_chapter(chapter + " x", source),
              "a chapter that does not exist is not noticed")
        check(pdf == pdf_wanted, f"the {language} interface names the guide {pdf}")
    i18n.activate(before)


def main() -> int:
    check_guide()
    check_release_lists()
    check_installer_quotes()
    check_named_chapter()
    for problem in problems:
        print(f"FAIL  {problem}")
    if problems:
        print(f"{len(problems)} problem(s)")
        return 1
    print("ok  the German guide and patch notes match the English ones")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
