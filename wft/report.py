"""The diagnostic report: one text file a person can pass on.

`wf report` and the button on the Settings page both call `write`. It reads and
writes only under the data folder, asks no server, and every line of it goes
through `wft.redact` before it reaches the disk.
"""
from __future__ import annotations

import datetime
import os
import re
import time
from pathlib import Path

from wft import config as config_mod
from wft import logfile, redact, startinfo, uilang, version
from wft.paths import private_dir

KEEP = 5
_NAME = re.compile(r"^report-\d{8}-\d{6}(-\d+)?\.txt$")
_STAMPED = re.compile(r"^\d{4}-\d\d-\d\d \d\d:\d\d:\d\d ")
LAST_LINES = 300
MAX_ERRORS = 30
MAX_ERROR_LINES = 60
MAX_LINE = 600
#: How much of the start of EE.log is searched for the game's language.
_EE_HEAD = 256 * 1024


def report_dir(cfg) -> Path:
    return cfg.data_dir_path() / "reports"


def saved(cfg) -> list[Path]:
    """The reports there are, oldest first."""
    try:
        return sorted((p for p in report_dir(cfg).iterdir()
                       if _NAME.match(p.name) and p.is_file()),
                      key=lambda p: (p.name[:22], len(p.name), p.name))
    except FileNotFoundError:
        return []


def _trash(path: Path) -> None:
    try:
        from PySide6.QtCore import QFile
        result = QFile.moveToTrash(str(path))
        if result[0] if isinstance(result, tuple) else result:
            return
    except ImportError:
        pass
    path.unlink()


def _log_files(cfg) -> list[Path]:
    try:
        return sorted(p for p in logfile.log_dir(cfg).iterdir()
                      if logfile._NAME.match(p.name) and p.is_file())
    except OSError:
        return []


def _log_lines(cfg) -> list[str]:
    lines: list[str] = []
    for path in _log_files(cfg):
        lines += path.read_text(encoding="utf-8", errors="replace").splitlines()
    return lines


def _entries(lines: list[str]) -> list[tuple[str, str]]:
    """(time, text) per entry; a line without a time belongs to the one above."""
    out: list[list] = []
    for line in lines:
        if _STAMPED.match(line):
            out.append([line[:19], [line[20:]]])
        elif out:
            out[-1][1].append(line)
    return [(at, "\n".join(body)) for at, body in out]


def _last_start(cfg, entries) -> list[str]:
    starts = [i for i, (_at, body) in enumerate(entries)
              if body.startswith("start: version ")]
    if not starts:
        return ["No start of the tracker window is in the log files."]
    after = entries[starts[-1]:]
    out = [f"{at} {body}" for at, body in after if body.startswith("start:")]
    markers = logfile.running_markers(cfg)
    ends = [f"{at} {body}" for at, body in after if body.startswith("end:")]
    if any(alive for _m, alive in markers):
        out.append("The tracker is running now.")
    elif markers:
        out.append("The last run did NOT end cleanly: it crashed, was killed, or "
                   "the computer was switched off.")
    elif ends:
        out.append(f"The last run ended cleanly: {ends[-1]}")
    else:
        out.append("The log does not say how the last run ended.")
    return out


def _errors(entries) -> list[str]:
    found: dict[str, list] = {}
    for at, body in entries:
        if not (body.startswith(("error:", "qt: critical", "qt: fatal"))
                or "Traceback (most recent call last)" in body):
            continue
        key = re.sub(r"0x[0-9a-f]+", "0x", body)
        entry = found.setdefault(key, [0, at, at, body])
        entry[0] += 1
        entry[2] = at
    if not found:
        return ["none"]
    out = []
    newest = sorted(found.values(), key=lambda e: e[2])[-MAX_ERRORS:]
    if len(found) > len(newest):
        out.append(f"({len(found) - len(newest)} older different errors left out)")
    for count, first, last, body in newest:
        out.append(f"--- {count} time(s), first {first}, last {last}")
        rows = body.split("\n")
        if len(rows) > MAX_ERROR_LINES:
            rows = rows[:5] + ["    ..."] + rows[-(MAX_ERROR_LINES - 6):]
        out += rows
    return out


def _doctor() -> list[str]:
    from wft import doctor
    return doctor.text().split("\n")


def _settings(cfg) -> list[str]:
    return startinfo.config_differences(cfg) or ["all defaults"]


def _game(cfg) -> list[str]:
    out = [f"interface language: {uilang.current(cfg)}"]
    try:
        from wft.capture import window as cap
        wanted = str(cfg.get("game.window_class", ""))
        game = cap.find_game(wanted) if wanted else None
        out.append(f"window: found, class {game.wm_class!r}, {game.width}x{game.height}"
                   if game else f"window: not found (looked for {wanted!r})")
    except Exception as exc:  # noqa: BLE001
        out.append(f"window: could not be asked ({type(exc).__name__}: {exc})")
    path = Path(os.path.expanduser(str(cfg.get("paths.ee_log", ""))))
    try:
        stat = path.stat()
        with open(path, "rb") as handle:
            head = handle.read(_EE_HEAD)
    except OSError as exc:
        return out + [f"EE.log: {path} ({type(exc).__name__})"]
    age = (time.time() - stat.st_mtime) / 3600
    out.append(f"EE.log: {path}, {stat.st_size} bytes, last written {age:.1f} hours ago")
    # Only the language code is taken out of the file, never a line of it.
    found = (re.search(rb"Using language: _?([A-Za-z-]{2,8})", head)
             or re.search(rb"-language:([A-Za-z-]{2,8})", head))
    out.append("game language: "
               + (found.group(1).decode() if found else "not named in EE.log"))
    return out


def _database(cfg) -> list[str]:
    from wft import doctor

    path = cfg.data_dir_path() / config_mod.DB_NAME
    if not path.is_file():
        return ["no database"]
    connection = doctor._read_only(path)
    try:
        number = connection.execute("PRAGMA user_version").fetchone()[0]
        out = [f"size {path.stat().st_size} bytes, schema user_version {number}"]
        tables = [row[0] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        out.append("rows: " + ", ".join(
            f"{table} " + str(connection.execute(
                f'SELECT COUNT(*) FROM "{table}"').fetchone()[0])
            for table in tables))
        if "meta" in tables:
            for key in ("last_update_at", "vaulted_updated_at",
                        "droptables_fetched_at", "droptables_last_update",
                        "profile_snapshot_at"):
                row = connection.execute(
                    "SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
                out.append(f"{key}: {row[0] if row else 'never'}")
    finally:
        connection.close()
    return out


def _fetches(cfg) -> list[str]:
    from wft import doctor

    path = cfg.data_dir_path() / config_mod.DB_NAME
    if not path.is_file():
        return ["no database"]
    connection = doctor._read_only(path)
    try:
        rows = connection.execute(
            "SELECT at, job, kind, status, detail FROM fetch_log "
            "ORDER BY at DESC, id DESC LIMIT 20").fetchall()
    finally:
        connection.close()
    return [f"{r['at']} UTC  {r['job']} ({r['kind']})  {r['status']}  {r['detail']}"
            for r in reversed(rows)] or ["none yet"]


def _crashes(cfg) -> list[str]:
    out = []
    for name in (logfile.PREVIOUS_CRASH_FILE, logfile.CRASH_FILE):
        path = logfile.log_dir(cfg) / name
        try:
            text = path.read_text(encoding="utf-8", errors="replace").strip()
            when = datetime.datetime.fromtimestamp(path.stat().st_mtime)
        except OSError:
            continue
        if text:
            out.append(f"--- {name}, last written {when:%Y-%m-%d %H:%M}")
            out += text.split("\n")[-200:]
    return out or ["none"]


def build(cfg, problem: str = "") -> str:
    """The whole report, already blacked out."""
    now = datetime.datetime.now().astimezone()
    lines = [
        "warframe-tracker diagnostic report",
        f"version {version.number()} ({version.describe()}), "
        f"written {now:%Y-%m-%d %H:%M %z}",
        "",
        "In this file: the output of `wf doctor`, the last start, your settings "
        "that differ from the defaults, the game window and facts about EE.log "
        "(never its content), row counts of the database (not what you own), the "
        "last requests to servers, errors and the last lines of the tracker's "
        "logs, crash traces. Names of your input devices and screens are in it.",
        "Blacked out: your home folder (~), login name (<user>), account id "
        "(<id>), player name (<player>), mail addresses (<mail>) and IP "
        "addresses (<ip>).",
        "Nothing was sent anywhere. You pass this file on yourself.",
    ]
    if problem:
        lines += ["", problem]
    try:
        entries = _entries(_log_lines(cfg))
    except OSError as exc:
        entries = []
        lines += ["", f"The log files could not be read: {exc}"]
    sections = (
        ("wf doctor", _doctor),
        ("last start", lambda: _last_start(cfg, entries)),
        ("settings that differ from the defaults", lambda: _settings(cfg)),
        ("game", lambda: _game(cfg)),
        ("database", lambda: _database(cfg)),
        ("requests to servers (newest last)", lambda: _fetches(cfg)),
        ("errors in the logs", lambda: _errors(entries)),
        (f"last {LAST_LINES} lines of the logs",
         lambda: _log_lines(cfg)[-LAST_LINES:] or ["none"]),
        ("crash traces", lambda: _crashes(cfg)),
    )
    for title, make in sections:
        lines += ["", f"=== {title} ==="]
        try:
            lines += make()
        except Exception as exc:  # noqa: BLE001 - one broken part is not the report
            lines.append(f"not available: {type(exc).__name__}: {exc}")
    hide = redact.Redactor(cfg)
    return "\n".join(hide.line(line)[:MAX_LINE]
                     for entry in lines for line in entry.split("\n")) + "\n"


def write(cfg=None) -> Path:
    """Write one report and keep the newest `KEEP`; returns its path."""
    problem = ""
    if cfg is None:
        try:
            cfg = config_mod.load()
        except Exception as exc:  # noqa: BLE001 - a broken config file is a reason to report
            import tomllib
            with open(config_mod._EXAMPLE, "rb") as handle:
                cfg = config_mod.Config(tomllib.load(handle), config_mod._EXAMPLE)
            problem = (f"The settings file cannot be read, the defaults are used: "
                       f"{type(exc).__name__}: {exc}")
    text = build(cfg, problem)
    private_dir(cfg.data_dir_path())
    folder = private_dir(report_dir(cfg))
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    path, extra = folder / f"report-{stamp}.txt", 1
    while path.exists():
        extra += 1
        path = folder / f"report-{stamp}-{extra}.txt"
    with open(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600),
              "w", encoding="utf-8") as handle:
        handle.write(text)
    for old in saved(cfg)[:-KEEP]:
        try:
            _trash(old)
        except OSError:
            pass
    return path
