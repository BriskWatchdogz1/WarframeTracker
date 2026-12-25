"""The tracker's own log, one file per ISO week.

For finding faults on a machine the developer cannot see: the lines the Rewards
page writes to stderr (readings, the hotkey and its device, clicks without a
position, bookings) and unhandled exceptions with their traceback also go to
`<data folder>/logs/YYYY-Www.log`. The 4 newest weeks are kept.

A run that was enabled also leaves: `running-<pid>` while it runs, so the
next start can say that a run did not end cleanly; `crash.txt` from
`faulthandler`, for crashes without a Python traceback; and every line that goes
to stderr.

Nothing here may cost a reading or the start: every failure is swallowed, with
at most one line on stderr per run.
"""
from __future__ import annotations

import contextlib
import datetime
import faulthandler
import os
import re
import sys
import threading
import time
import traceback
from pathlib import Path

from wft import redact
from wft.paths import private_dir, tilde

KEEP_WEEKS = 4
_NAME = re.compile(r"^\d{4}-W\d{2}\.log$")

_cfg = None
_lock = threading.Lock()
_complained = False

CRASH_FILE = "crash.txt"
PREVIOUS_CRASH_FILE = "crash-previous.txt"
_MARKER = "running-"
#: At most this many different lines from one noisy source in one run.
MAX_NOISY_LINES = 300

#: What `enable` set up, for `finish` and `disable` to take back.
_run: dict = {}
#: key -> [time of the line written, how many like it were left out, the line]
_recent: dict = {}
_noisy: dict = {}
_local = threading.local()


def log_dir(cfg) -> Path:
    """The folder of the log files; from the same data folder as the database."""
    return cfg.data_dir_path() / "logs"


def week_file_name(ts: float) -> str:
    """`2026-W43.log` for the ISO week of the timestamp (year of the week, so the
    turn of the year can give 2026-W53 and 2027-W01)."""
    iso = datetime.datetime.fromtimestamp(ts).isocalendar()
    year, week = iso[0], iso[1]
    return f"{year:04d}-W{week:02d}.log"


def current_file(cfg, ts: float | None = None) -> Path:
    return log_dir(cfg) / week_file_name(time.time() if ts is None else ts)


def file_line(body: str, ts: float) -> str:
    """`YYYY-MM-DD HH:MM:SS <tag>: <text>`; `body` is the tagged text.

    The home folder is written as `~`: the file is passed on when something is
    wrong, and the path carries the login name."""
    return (time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts)) + " "
            + redact.patterns(tilde(body)))


def _complain(exc: BaseException) -> None:
    global _complained
    if not _complained:
        _complained = True
        try:
            with muted():
                print(f"warning: log file not written: {exc}", file=sys.stderr)
        except Exception:  # noqa: BLE001
            pass


def tidy(cfg, keep: int = KEEP_WEEKS) -> None:
    """Delete the log files of older weeks; only names exactly `YYYY-Www.log`."""
    try:
        files = sorted(p for p in log_dir(cfg).iterdir()
                       if _NAME.match(p.name) and p.is_file())
        for old in files[:-keep] if keep > 0 else files:
            old.unlink()
    except FileNotFoundError:
        pass
    except Exception as exc:  # noqa: BLE001
        _complain(exc)


def append(cfg, body: str, ts: float) -> None:
    """Append one line to the file of the week of `ts`, flushed at once."""
    try:
        path = current_file(cfg, ts)
        with _lock:
            private_dir(cfg.data_dir_path())
            path.parent.mkdir(exist_ok=True)
            with open(path, "a", encoding="utf-8") as handle:
                handle.write(file_line(body, ts) + "\n")
                handle.flush()
    except Exception as exc:  # noqa: BLE001
        _complain(exc)


@contextlib.contextmanager
def muted():
    """What this thread prints to stderr inside is not copied to the log."""
    before = getattr(_local, "muted", False)
    _local.muted = True
    try:
        yield
    finally:
        _local.muted = before


class _Tee:
    """stderr as before, and every whole line of it in the log as well.

    A start from the menu leaves stderr where nobody looks."""

    def __init__(self, original):
        self.original = original
        self._buffer = ""

    def write(self, text):
        if self.original is not None:
            self.original.write(text)
        if not getattr(_local, "muted", False):
            *lines, self._buffer = (self._buffer + str(text)).split("\n")
            for line in lines:
                if line.strip():
                    noisy("stderr", line.rstrip())
        return len(text)

    def flush(self):
        if self.original is not None:
            self.original.flush()

    def __getattr__(self, name):
        return getattr(self.original, name)


def limited(body: str, key=None, window: float = 60.0) -> None:
    """`write`, but a line like one of the last `window` seconds is only counted.

    `key` says what "like" means; without it, the same text. The next line that
    is written for the key, or the end of the run, names the count."""
    if _cfg is None:
        return
    key = body if key is None else key
    now = time.monotonic()
    with _lock:
        last = _recent.get(key)
        if last is not None and now - last[0] < window:
            last[1] += 1
            last[2] = body
            return
        left_out = last[1] if last else 0
        _recent[key] = [now, 0, body]
    if left_out:
        body += f"  ({left_out} more like it since the last one)"
    write(body)


def noisy(source: str, text: str) -> None:
    """A line of a source that can repeat without end (stderr, Qt): once an hour
    per wording (numbers aside), and `MAX_NOISY_LINES` wordings per run."""
    if _cfg is None:
        return
    key = (source, re.sub(r"\d+", "N", text))
    seen = _noisy.setdefault(source, set())
    if key not in seen:
        if len(seen) >= MAX_NOISY_LINES:
            limited(f"{source}: further different lines are not recorded",
                    window=float("inf"))
            return
        seen.add(key)
    limited(f"{source}: {text}", key=key, window=3600.0)


def error(title: str, trace: str) -> None:
    """An error block with its traceback; the same one again within an hour is
    only counted (numbers aside)."""
    body = f"error: {title}\n{trace.rstrip()}"
    limited(body, key=re.sub(r"\d+", "N", body), window=3600.0)


def exception(title: str) -> None:
    """Inside an `except` block: the traceback to the log and to stderr."""
    error(title, traceback.format_exc())
    with muted():
        traceback.print_exc()


def _alive(pid: int) -> bool:
    """Whether that process is another tracker window that still runs."""
    if pid == os.getpid():
        return False
    try:
        return b"wf-gui" in Path(f"/proc/{pid}/cmdline").read_bytes()
    except OSError:
        return False


def running_markers(cfg) -> list[tuple[Path, bool]]:
    """(marker, whether its process still runs) for every run not ended cleanly."""
    found = []
    try:
        for marker in sorted(log_dir(cfg).glob(_MARKER + "*")):
            number = marker.name[len(_MARKER):]
            if number.isdigit():
                found.append((marker, _alive(int(number))))
    except OSError:
        pass
    return found


def _begin_run(cfg) -> None:
    """The marker of this run and the crash file; what an earlier one left."""
    folder = log_dir(cfg)
    private_dir(cfg.data_dir_path())
    folder.mkdir(exist_ok=True)
    others = False
    for marker, alive in running_markers(cfg):
        if alive:
            others = True
            write(f"start: another tracker is running (process {marker.name[len(_MARKER):]})")
            continue
        began = marker.read_text(encoding="utf-8", errors="replace").strip()
        write(f"start: the last run did not end cleanly (it started {began})")
        marker.unlink()
    crash = folder / CRASH_FILE
    if not others and crash.is_file() and crash.stat().st_size:
        os.replace(crash, folder / PREVIOUS_CRASH_FILE)
        write(f"start: an earlier run left a crash trace, now in {PREVIOUS_CRASH_FILE}")
    marker = folder / f"{_MARKER}{os.getpid()}"
    marker.write_text(time.strftime("%Y-%m-%d %H:%M:%S") + "\n", encoding="utf-8")
    _run["marker"] = marker
    handle = open(crash, "a", encoding="utf-8")
    _run["crash"], _run["faulthandler"] = handle, faulthandler.is_enabled()
    faulthandler.enable(file=handle, all_threads=True)


def enable(cfg) -> None:
    """Start writing for this run: tidy, the start line, the run's marker, the
    crash file, stderr and the exception hooks.
    Not called by the self-test or by anything that only builds pictures."""
    global _cfg
    _cfg = cfg
    tidy(cfg)
    try:
        from wft import version
        write(f"start: version {version.number()} ({version.describe()})")
        _begin_run(cfg)
    except Exception as exc:  # noqa: BLE001
        _complain(exc)
    previous = sys.excepthook

    def hook(kind, value, tb):
        error("unhandled exception",
              "".join(traceback.format_exception(kind, value, tb)))
        with muted():
            previous(kind, value, tb)

    sys.excepthook = hook
    old_thread = threading.excepthook

    def thread_hook(args):
        error("unhandled exception in thread", "".join(traceback.format_exception(
            args.exc_type, args.exc_value, args.exc_traceback)))
        with muted():
            old_thread(args)

    threading.excepthook = thread_hook
    _run["hooks"] = (previous, old_thread)
    if sys.stderr is not None:
        _run["stderr"] = sys.stderr
        sys.stderr = _Tee(sys.stderr)


def _flush_counts() -> None:
    with _lock:
        left = [(entry[2], entry[1]) for entry in _recent.values() if entry[1]]
        _recent.clear()
    for body, count in left:
        write(f"repeated: {body.splitlines()[0]}  ({count} more like it)")


def forget_run() -> None:
    """This run ends on purpose: take its marker away, write nothing."""
    marker = _run.pop("marker", None)
    if marker is not None:
        try:
            marker.unlink(missing_ok=True)
        except OSError as exc:
            _complain(exc)


def finish(how: str) -> None:
    """The line of a clean end. Does nothing for a run that was not enabled."""
    if "marker" not in _run:
        return
    _flush_counts()
    write(f"end: {how}")
    forget_run()


def disable() -> None:
    """Take back everything `enable` did. For the tests."""
    global _cfg, _complained
    forget_run()
    if "hooks" in _run:
        sys.excepthook, threading.excepthook = _run["hooks"]
    if "stderr" in _run:
        sys.stderr = _run["stderr"]
    if "crash" in _run:
        faulthandler.disable()
        _run["crash"].close()
        if _run["faulthandler"]:
            faulthandler.enable()
    _run.clear()
    _recent.clear()
    _noisy.clear()
    _cfg, _complained = None, False


def write(body: str, ts: float | None = None) -> None:
    """Write one tagged line if logging is enabled for this run; else nothing."""
    if _cfg is not None:
        append(_cfg, body, time.time() if ts is None else ts)
