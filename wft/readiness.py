"""What is set up on this machine and what is not: one answer for every reader.

`wf doctor` prints it for the terminal, the Setup page draws it as cards and
the Rewards page decides from it whether to say "Ready". Three readers asking
the same question through three pieces of code is how a page ends up saying
"Ready" while the diagnosis beside it says the hotkey cannot work (the first
newcomer was told "Ready - press F23" with no data and no usable key). So each
question is asked here, once, and every reader formats the answer.

Like `wft.doctor` this imports nothing outside the standard library when it
loads: every dependency is probed inside its own check, because the checks
have to work when the thing they ask about is broken.

A `Check` carries a `state` word (what is the case), `ok` (is that good
enough to go on), `detail` (the plain facts, as `wf doctor` prints them) and
`todo` (what to do, short, when it is not ok). Nothing here writes a file or
touches the network.
"""
from __future__ import annotations

import grp
import importlib
import importlib.util
import os
import pwd
import shutil
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from wft import logfile, portable
from wft.ages import age_phrase, calendar_days, local_time
from wft.i18n import N_, dated, error_text, join, msg


@dataclass(frozen=True)
class Check:
    name: str            # data, input, hotkey, ee_log, window, inventory
    state: str           # the word for the case, per check
    ok: bool
    detail: str
    todo: str = ""
    info: dict = field(default_factory=dict)


def current_user() -> str:
    return pwd.getpwuid(os.getuid()).pw_name


def input_group_state(user: str | None = None) -> str:
    """`missing`, `pending` (listed, not yet active) or `active`, for the 'input' group.

    The middle state is the common trap: `usermod -aG` changes /etc/group at
    once, but the running session keeps its old groups until the next login.
    install.sh asks the same question in shell; the three words are the
    contract between the two.
    """
    user = user or current_user()
    try:
        entry = grp.getgrnam("input")
    except KeyError:
        return "missing"
    listed = user in entry.gr_mem or pwd.getpwnam(user).pw_gid == entry.gr_gid
    if not listed:
        return "missing"
    return "active" if entry.gr_gid in os.getgroups() else "pending"


def input_group_command(user: str) -> str:
    """The command that puts `user` into the group; install.sh runs the same.

    Universal Blue systems (Bazzite, ...) are atomic: their `input` group is
    not in /etc/group, where `usermod` looks, and their `ujust` recipe copies
    it there first.
    """
    if shutil.which("ujust"):
        return "ujust add-user-to-input-group add"
    return f"sudo usermod -aG input {user}"


# -- the program's parts ------------------------------------------------------
# What `wf doctor` lists and, in the portable download, the Setup page and
# install.sh ask too. Each entry is (level, name, detail), level OK, INFO, WARN
# or FAIL.

Part = tuple[str, str, str]


def _run(cmd: list[str], timeout: float = 10) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.SubprocessError):
        return None


def module_parts() -> list[Part]:
    results: list[Part] = []
    # (module, package named in the message, level when it is missing)
    wanted = [("PySide6", "pyside6", "FAIL"), ("cv2", "python-opencv", "FAIL"),
              ("numpy", "python-numpy", "FAIL"), ("rapidfuzz", "python-rapidfuzz", "FAIL"),
              ("evdev", "python-evdev", "WARN"), ("PIL", "python-pillow", "FAIL"),
              ("tesserocr", "tesserocr, optional", "INFO")]
    for module, package, level in wanted:
        hint = (portable.package_hint(package)
                if portable.active() and level != "INFO" else package)
        try:
            loaded = importlib.import_module(module)
        except Exception as exc:  # noqa: BLE001 - a broken install can raise anything
            logfile.write(f"module {module} not importable: "
                          f"{type(exc).__name__}: {exc}")
            results.append((level, f"module {module}",
                            msg("does not load ({hint})", hint=hint)))
            continue
        results.append(("OK", f"module {module}", str(getattr(loaded, "__version__", "") or "")))
    return results


def tool_parts() -> list[Part]:
    results: list[Part] = []
    tesseract = shutil.which("tesseract")
    if not tesseract:
        results.append(("FAIL", "tesseract",
                        msg("not found ({hint})",
                            hint=portable.package_hint("tesseract"))))
    else:
        results.append(("OK", "tesseract", tesseract))
        langs = _run([tesseract, "--list-langs"])
        if langs is None:
            results.append(("FAIL", "tesseract eng", msg("could not run tesseract --list-langs")))
        elif "eng" in langs.stdout.split():
            results.append(("OK", "tesseract eng", N_("language data present")))
        else:
            results.append(("FAIL", "tesseract eng",
                            msg("missing ({hint})",
                                hint=portable.package_hint("tesseract-data-eng"))))
        if portable.active() and langs is not None:
            # The download ships German too; the package list of a normal
            # install does the same, and `check_language` asks when it matters.
            results.append(("OK", "tesseract deu", N_("language data present"))
                           if "deu" in langs.stdout.split() else
                           ("WARN", "tesseract deu",
                            msg("missing ({hint})",
                                hint=portable.package_hint("tesseract-data-deu"))))
    for tool, package in (("xdotool", "xdotool"), ("xprop", "xorg-xprop")):
        path = shutil.which(tool)
        results.append(("OK", tool, path) if path
                       else ("WARN", tool, msg("not found ({hint})",
                                               hint=portable.system_hint(package))))
    path = shutil.which("notify-send")
    results.append(("OK", "notify-send", path) if path
                   else ("INFO", "notify-send",
                         msg("not found ({hint}): no desktop notification",
                             hint=portable.system_hint("libnotify"))))
    return results


def _missing_libraries(library: Path) -> list[str] | None:
    """The shared libraries `library` asks for and the system does not have,
    None when that cannot be told."""
    done = _run(["ldd", str(library)])
    if done is None or done.returncode != 0:
        return None
    return sorted({line.split()[0] for line in done.stdout.splitlines()
                   if "not found" in line})


def library_parts() -> list[Part]:
    """What the bundled packages borrow from the system: the C libraries of
    X11 and of Qt's window system plugins."""
    import ctypes
    import ctypes.util

    results: list[Part] = []
    name = ctypes.util.find_library("X11")
    try:
        if not name:
            raise OSError("not found")
        ctypes.CDLL(name)
        results.append(("OK", "libX11", name))
    except OSError:
        results.append(("FAIL", "libX11",
                        N_("not found: the game window cannot be captured")))
    for module in ("PySide6.QtWidgets", "PySide6.QtNetwork"):
        try:
            importlib.import_module(module)
        except Exception as exc:  # noqa: BLE001 - a missing system library
            results.append(("FAIL", module, msg("does not load: {error}", error=str(exc))))
    spec = importlib.util.find_spec("PySide6")
    plugins = (Path(spec.origin).parent / "Qt" / "plugins" / "platforms"
               if spec and spec.origin else None)
    for label, filename, level, effect in (
            ("Qt on Wayland", "libqwayland.so", "WARN",
             N_("the window may not open on a Wayland desktop")),
            ("Qt on X11", "libqxcb.so", "WARN",
             N_("the overlays will not work"))):
        library = plugins / filename if plugins else None
        if library is None or not library.is_file():
            results.append((level, label, msg("{file} is not there: {effect}", file=filename,
                                       effect=effect)))
            continue
        missing = _missing_libraries(library)
        if missing is None:
            results.append(("INFO", label, N_("its system libraries cannot be checked (no ldd)")))
        elif missing:
            results.append((level, label,
                            msg("system libraries missing: {libraries} - {effect}",
                                libraries=" ".join(missing), effect=effect)))
        else:
            results.append(("OK", label, N_("system libraries present")))
    return results


@lru_cache(maxsize=1)
def program_check() -> Check:
    """The portable download's parts in one answer, for the Setup page.

    Kept for the life of the process: the page asks every two seconds, and
    what is missing from a system does not change while the program runs.
    """
    parts = module_parts() + tool_parts() + library_parts()
    bad = [part for part in parts if part[0] in ("FAIL", "WARN")]
    if not bad:
        return Check("program", "ok", True, N_("all parts present"), "",
                     {"parts": parts})
    state = "broken" if any(part[0] == "FAIL" for part in bad) else "limited"
    detail = join("; ", (msg("{name}: {text}", name=name, text=text)
                         for _level, name, text in bad))
    return Check("program", state, False, detail, N_("create a report: Settings, tab Rewards"),
                 {"parts": parts})


# -- the checks -------------------------------------------------------------

def data_check(cfg) -> Check:
    """Is the game data (items, relics, drop tables) built, and how old."""
    from wft.data import status

    data = status.read(cfg, read_only=True)
    todo = N_("download the game data")
    if not data.readable:
        return Check("data", "missing", False,
                     N_("not built yet - Setup -> Download game data"), todo)
    if data.last_update is None:
        # The database file exists (the program creates it on start) but no
        # update ever ran: there is nothing in it to match names against.
        return Check("data", "unrecorded", False,
                     N_("built, but no update time recorded"), todo)
    stamp = dated(local_time(data.last_update), time=True)
    days = data.age_days
    remind = int(cfg.get("update.remind_after_days", 14) or 0)
    detail = msg("last update {stamp} ({age})", stamp=stamp,
                 age=age_phrase(days))
    info = {"stamp": stamp, "days": days, "remind": remind}
    if remind and days > remind:
        return Check("data", "old", True,
                     msg("{detail}, older than the {days}-day reminder",
                         detail=detail, days=remind), "", info)
    return Check("data", "ok", True, detail, "", info)


def readable_key_devices() -> int | None:
    """How many input devices this account can read, None without python-evdev."""
    from wft.capture import keys

    if keys.evdev is None:
        return None
    devices = list(keys.key_devices())
    for device in devices:
        device.close()
    return len(devices)


def input_check(user: str | None = None) -> Check:
    """May the tool read the keyboard: group `input`, or any readable device.

    Reading a device is what counts, the group is how one normally gets there.
    So a machine where a device is readable anyway is ready, and one where the
    group is listed but the session is older than the change is not.
    """
    state = input_group_state(user)
    devices = readable_key_devices()
    info = {"group": state, "devices": devices, "user": user or current_user()}
    if devices is None:
        return Check("input", "no_evdev", False, N_("python-evdev missing"),
                     N_("install python-evdev"), info)
    if devices > 0:
        return Check("input", "active", True,
                     msg("{count} readable input device(s)", count=devices),
                     "", info)
    if state == "pending":
        return Check("input", "pending", False,
                     N_("member of 'input', but not active yet - log out and "
                        "back in"),
                     N_("log out and back in so keyboard access starts"), info)
    if state == "missing":
        return Check("input", "missing", False,
                     N_("not a member of 'input'; the hotkey cannot read input "
                        "devices"),
                     N_("give yourself keyboard access"), info)
    return Check("input", "no_device", False, N_("no readable key device"),
                 N_("no keyboard device could be read"), info)


def hotkey_check(cfg) -> Check:
    """Is a hotkey configured, and is it a name the listener understands."""
    from wft.capture import keys

    key = str(cfg.get("hotkey.key", "") or "").strip()
    info = {"key": key}
    if not key:
        return Check("hotkey", "unset", False, N_("none configured"),
                     N_("choose a hotkey"), info)
    if keys.evdev is None:
        return Check("hotkey", "unchecked", False,
                     msg("{key} (not validated, python-evdev missing)", key=key),
                     N_("install python-evdev"), info)
    if keys.key_code(key) is None:
        return Check("hotkey", "unknown", False,
                     msg("{key} is not a known key name", key=repr(key)),
                     N_("choose the hotkey again"), info)
    return Check("hotkey", "ok", True, key, "", info)


def ee_log_check(cfg) -> Check:
    """Does paths.ee_log exist; if not, does a search of the Steam libraries find one."""
    from wft import gamelog

    path = cfg.path("paths.ee_log")
    try:
        modified = path.stat().st_mtime
    except OSError:
        found = gamelog.find_for(cfg)
        return Check("ee_log", "missing", False,
                     msg("not found at {path}", path=path), "",
                     {"path": path, "found": found})
    age = (time.time() - modified) / 86400
    written = datetime.fromtimestamp(modified, tz=timezone.utc)
    when = dated(local_time(written), time=True)
    return Check("ee_log", "found", True,
                 msg("found, last written {when} ({age})", when=when,
                     age=age_phrase(calendar_days(written))), "",
                 {"path": path, "when": when, "days": age})


def window_check(cfg) -> Check:
    """Is the game window there right now (the tool finds it by name)."""
    if not os.environ.get("DISPLAY"):
        return Check("window", "no_display", False, N_("no DISPLAY, cannot look"))
    try:
        from wft.capture import window

        found = window.find_game(str(cfg.get("game.window_class", "")))
    except Exception as exc:  # noqa: BLE001 - CaptureError, or X11 not loadable
        return Check("window", "error", False, error_text(exc))
    if found is None:
        return Check("window", "absent", False,
                     N_("not found - game not running?"))
    return Check("window", "found", True, f"{found.width}x{found.height} {found.wm_class!r}",
                 "", {"width": found.width, "height": found.height})


def _local_day(stamp: str) -> str | None:
    """The journal writes UTC (`datetime('now')`); the card names the user's day."""
    moment = local_time(str(stamp)[:19])
    return dated(moment) if moment else None


def inventory_check(cfg, connection=None) -> Check:
    """What the last recording or screenshot import left in the inventory.

    The Setup card "Your inventory" and the status line of the Import page both
    say it from this answer, so they cannot say two things. `state` is `empty`
    (nothing from an import: the inventory is empty or hand-entered) or `held`;
    a hint, never a required step, so `ok` only says there is something.

    `info`: `parts` (pieces held), `kinds` (how many different ones), `items`
    (built items held) and `when` (the local day of the newest import that was
    not taken back, "YYYY-MM-DD", or None when the journal has none - a database
    older than the journal). Pass an open `connection` to reuse it; without
    one the database is opened read-only and not created.
    """
    import sqlite3

    from wft.config import DB_NAME
    from wft.data import db as dbq

    info = {"parts": 0, "kinds": 0, "items": 0, "when": None}
    own = None
    try:
        if connection is None:
            path = cfg.data_dir_path() / DB_NAME
            if not path.is_file():
                return Check("inventory", "empty", False,
                             N_("nothing imported yet"),
                             N_("import your inventory"), info)
            own = connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            connection.row_factory = sqlite3.Row
        summary = dbq.inventory_summary(connection)
        parts = summary["parts"].get("video")
        items = summary["items"].get("video")
        held = dbq.holdings_counts(connection, "video")
        info.update(parts=held["parts"][1], kinds=held["parts"][0],
                    items=held["items"][1])
        try:
            row = connection.execute(
                "SELECT MAX(written_at) FROM imports "
                "WHERE kind = 'scan' AND undone_at IS NULL").fetchone()
            info["when"] = _local_day(row[0]) if row and row[0] else None
        except sqlite3.Error:
            pass        # a database from before the journal: no date, not no inventory
    except sqlite3.Error:
        return Check("inventory", "empty", False,
                     N_("nothing imported yet"), N_("import your inventory"),
                     info)
    finally:
        if own is not None:
            own.close()
    if not parts and not items:
        return Check("inventory", "empty", False,
                     N_("nothing imported yet"), N_("import your inventory"),
                     info)
    when = info["when"] or N_("date unknown")
    return Check("inventory", "held", True,
                 msg("{parts} parts and {items} built items read from a "
                     "recording, last import {when}",
                     parts=info["parts"], items=info["items"], when=when),
                 "", info)


# -- what is required -------------------------------------------------------

def required(cfg) -> list[Check]:
    """The steps without which a reward screen cannot be read, in the order to do them.

    Not the log (the tool works without it, a little less certain) and not the
    game window (it only exists while the game runs).
    """
    return [data_check(cfg), input_check(), hotkey_check(cfg)]


def open_required(cfg) -> list[Check]:
    return [check for check in required(cfg) if not check.ok]


def ready(cfg) -> bool:
    return not open_required(cfg)


#: Where KDE's own switch is, in the words of its settings page (Plasma 6.7.5,
#: kcm_notifications). Said by `wf doctor` and on the Settings page.
FULLSCREEN_DND_HINT = N_(
    "KDE holds notifications back while a fullscreen window has focus, so the "
    "recommendation does not appear while the game is in front. To change "
    "that: System Settings > Notifications, Do Not Disturb mode, Enable "
    "automatically: untick \"While a fullscreen application is focused\".")


def notifications_held_in_fullscreen() -> bool | None:
    """Whether KDE Plasma mutes notifications while a fullscreen window has focus.

    Plasma 6 switches Do Not Disturb on by itself while a fullscreen
    application is focused, and the game is one, so on a default desktop the
    notification of a reading is never shown while it could help. Measured on
    Plasma 6.7.5: the default (`defaultWhenFullscreenValue_helper` in
    libnotificationmanager) returns 1, and plasmanotifyrc holds the key only
    once somebody changed it - hence `--default true`.

    None where this cannot be told: not a KDE session, or no kreadconfig6.
    Nothing is claimed about other desktops.
    """
    import shutil
    import subprocess

    if "KDE" not in os.environ.get("XDG_CURRENT_DESKTOP", "").upper():
        return None
    tool = shutil.which("kreadconfig6")
    if tool is None:
        return None
    try:
        done = subprocess.run(
            [tool, "--file", "plasmanotifyrc", "--group", "DoNotDisturb",
             "--key", "WhenFullscreen", "--default", "true"],
            capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    value = done.stdout.strip().lower()
    return value == "true" if value in ("true", "false") else None
