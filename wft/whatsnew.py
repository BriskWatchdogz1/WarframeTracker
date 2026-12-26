"""The list of releases (wft/whatsnew.toml) and what can be said about it.

The file is the only place a version number is written down. Everything else
asks here: the running version is its newest entry, the "What's new" window
shows its entries, and the release script compares it with PATCHNOTES.md.
"""
from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

DEFAULT_FILE = Path(__file__).resolve().parent / "whatsnew.toml"
#: interface language -> the file with its lines. Version numbers and dates are
#: those of `DEFAULT_FILE` alone.
TRANSLATIONS = {"de": DEFAULT_FILE.with_name("whatsnew.de.toml")}
_NUMBER = re.compile(r"^\d+(\.\d+)*$")


@dataclass(frozen=True)
class Release:
    version: str
    date: str          # "YYYY-MM-DD", or "" while not shipped
    lines: tuple[str, ...]


def key(version: str) -> tuple[int, ...]:
    """A version as numbers, so that 1.10 is newer than 1.9."""
    text = str(version).strip()
    if not _NUMBER.match(text):
        raise ValueError(f"not a version number: {version!r}")
    return tuple(int(part) for part in text.split("."))


def load(path: Path | str | None = None) -> list[Release]:
    """Every release, newest first. Raises on a file that is not usable."""
    source = Path(path) if path else DEFAULT_FILE
    with open(source, "rb") as handle:
        data = tomllib.load(handle)
    found = []
    for row in data.get("release", []):
        lines = tuple(str(line) for line in row.get("lines", []))
        found.append(Release(str(row["version"]), str(row.get("date", "")), lines))
    if not found:
        raise ValueError(f"{source}: no [[release]] entry")
    found.sort(key=lambda release: key(release.version), reverse=True)
    return found


@lru_cache(maxsize=1)
def releases() -> tuple[Release, ...]:
    return tuple(load())


@lru_cache(maxsize=None)
def _translated(path: Path) -> dict[str, tuple[str, ...]]:
    """version -> lines of a translated file; empty when it is not usable."""
    try:
        return {release.version: release.lines for release in load(path)}
    except (OSError, ValueError, KeyError, tomllib.TOMLDecodeError):
        return {}


def lines_in(release: Release, language: str) -> tuple[str, ...]:
    """The lines of `release` in `language`; the English ones where that
    language has none for this version."""
    path = TRANSLATIONS.get(language)
    return (_translated(path).get(release.version) if path else None) or release.lines


def newest(path: Path | str | None = None) -> Release:
    return load(path)[0] if path else releases()[0]


def is_newer(version: str, than: str) -> bool:
    return key(version) > key(than)


def unseen(seen: str, path: Path | str | None = None) -> list[Release]:
    """The releases newer than `seen` ("" = none seen: all of them)."""
    every = load(path) if path else list(releases())
    if not seen:
        return every
    try:
        seen_key = key(seen)
    except ValueError:
        return every
    return [r for r in every if key(r.version) > seen_key]


# -- the release check (packaging/make-release.sh) ----------------------------

_HEADING = re.compile(r"^##\s+(\d+(?:\.\d+)*)(?:\s+[—–-]\s+(\d{4}-\d{2}-\d{2}))?\s*$")


def _sections(patchnotes_file: Path) -> list[tuple[str, int, list[str]]]:
    """Every '## ' section: its heading, its number of entries, its lines."""
    found: list[list] = []
    for line in patchnotes_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            found.append([line.rstrip(), 0, []])
        elif found:
            found[-1][1] += line.startswith("- ")
            found[-1][2].append(line)
    return [tuple(section) for section in found]


def _continuations(lines: list[str]) -> list[str]:
    """The lines of a section that carry an entry onto a second line."""
    return [line.strip() for line in lines
            if line.startswith((" ", "\t")) and line.strip()]


def check_translations(whatsnew_file: Path | str,
                       patchnotes_file: Path | str) -> list[str]:
    """The translated files beside the two English ones (`x.de.toml` beside
    `x.toml`, `x.de.md` beside `x.md`) against them: the same versions, the same
    number of lines, one line per entry. A file that is not there is not looked
    at; the release script asks for them itself."""
    problems = []
    for language in TRANSLATIONS:
        english = Path(whatsnew_file)
        other = english.with_name(f"{english.stem}.{language}{english.suffix}")
        if other.is_file():
            try:
                pairs = [[(r.version, len(r.lines)) for r in load(path)]
                         for path in (english, other)]
            except (OSError, ValueError, KeyError, tomllib.TOMLDecodeError) as exc:
                problems.append(f"{other.name}: cannot be read ({exc})")
            else:
                if pairs[0] != pairs[1]:
                    wrong = sorted(set(pairs[0]) ^ set(pairs[1]), key=str)
                    problems.append(f"{other.name}: (version, number of lines) differ "
                                    f"from {english.name}: {wrong or 'the order'}")
        english = Path(patchnotes_file)
        other = english.with_name(f"{english.stem}.{language}{english.suffix}")
        if not other.is_file():
            continue
        ours, theirs = _sections(english), _sections(other)
        if [s[:2] for s in ours] != [s[:2] for s in theirs]:
            wrong = sorted({s[:2] for s in ours} ^ {s[:2] for s in theirs})
            problems.append(f"{other.name}: (heading, entries) differ from "
                            f"{english.name}: {wrong or 'the order'}")
        for line in _continuations(theirs[0][2] if theirs else []):
            problems.append(f"{other.name}: an entry of the newest section runs onto "
                            f"a second line ({line[:40]!r}); one line per entry")
    return problems


def check_release(whatsnew_file: Path | str, patchnotes_file: Path | str) -> list[str]:
    """What stops a release: an empty list means the two files agree.

    The newest entry of whatsnew.toml needs a date, and the newest heading of
    PATCHNOTES.md ("## 1.2 — 2026-10-21") must carry the same number and date.
    Each entry of that newest section is one line, the bold headline only: an
    explanation under it is what GUIDE.pdf is for (owner's rule; the 1.5.1
    notes first went out with four-line entries).
    """
    problems = []
    try:
        top = load(whatsnew_file)[0]
    except (OSError, ValueError, KeyError, tomllib.TOMLDecodeError) as exc:
        return [f"{whatsnew_file}: cannot be read ({exc})"]
    if not top.date:
        problems.append(f"whatsnew.toml: version {top.version} has no date")
    heading = None
    lines = Path(patchnotes_file).read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if line.startswith("## "):
            heading = _HEADING.match(line)
            if heading is None:
                return [f"PATCHNOTES.md: newest heading is not '## <number> — "
                        f"<YYYY-MM-DD>': {line!r}"]
            break
    if heading is None:
        return ["PATCHNOTES.md: no '## ' heading"]
    for line in lines[index + 1:]:
        if line.startswith("## "):
            break
        if line.startswith((" ", "\t")) and line.strip():
            problems.append("PATCHNOTES.md: an entry of the newest section runs onto a "
                            f"second line ({line.strip()[:40]!r}); one line per entry, "
                            "the headline only")
    number, date = heading.group(1), heading.group(2) or ""
    if number != top.version:
        problems.append(f"version differs: whatsnew.toml says {top.version}, "
                        f"PATCHNOTES.md says {number}")
    if not date:
        problems.append("PATCHNOTES.md: the newest heading has no date")
    elif top.date and date != top.date:
        problems.append(f"date differs: whatsnew.toml says {top.date}, "
                        f"PATCHNOTES.md says {date}")
    return problems


def main(argv: list[str] | None = None) -> int:
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    # --translations: only the translated files, which need no date.
    only_translations = args[:1] == ["--translations"]
    if only_translations:
        del args[0]
    if len(args) != 2:
        print("usage: python3 -m wft.whatsnew [--translations] WHATSNEW.toml "
              "PATCHNOTES.md", file=sys.stderr)
        return 2
    problems = [] if only_translations else check_release(args[0], args[1])
    problems += check_translations(args[0], args[1])
    for problem in problems:
        print(f"FAIL: {problem}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
