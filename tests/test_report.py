#!/usr/bin/env python3
"""The diagnostic report and what the log records of a run.

Everything happens in scratch folders with a made-up home, login and account;
nothing of the machine's own settings or data is read or written, and no
request leaves it.

Run: python3 tests/test_report.py
"""
from __future__ import annotations

import io
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import urllib.error
from pathlib import Path

import pin_language  # noqa: E402,F401  the interface in English
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SCRATCH = Path(tempfile.mkdtemp(prefix="wft-report-"))
LOGIN = "zanetester"
PLAYER = "OrdisFanatic"
ACCOUNT = "0123456789abcdef01234567"
OTHER_ID = "fedcba9876543210fedcba98"
# Put together: the export gate refuses a written-out address.
MAIL = "someone.private" + "@" + "example.org"
IP4, IP6 = "203.0.113.77", "2001:db8::4f:1"
HOME = SCRATCH / "home" / LOGIN
HOME.mkdir(parents=True)
os.environ.update(HOME=str(HOME), USER=LOGIN, LOGNAME=LOGIN,
                  XDG_CONFIG_HOME=str(HOME / ".config"),
                  XDG_DATA_HOME=str(HOME / ".local/share"),
                  QT_QPA_PLATFORM="offscreen")

from wft import config, logfile, net, redact, report  # noqa: E402

problems: list[str] = []


def expect(ok, text: str) -> None:
    if not ok:
        problems.append(text)


def log_text(cfg) -> str:
    return "".join(p.read_text() for p in sorted(logfile.log_dir(cfg).glob("*.log")))


def check_what_is_blacked_out() -> None:
    plain = ("version 1.6.0.1 (abc1234), at 12:30:11 and 12:30:11:245, std::foo, "
             "WARNING: ok")
    expect(redact.patterns(plain) == plain,
           f"blacked out too much: {redact.patterns(plain)}")
    got = redact.patterns(f"{MAIL} {IP4}. [{IP6}] ::1 playerId={ACCOUNT}&x {OTHER_ID}")
    expect(got == "<mail> <ip>. [<ip>] <ip> playerId=<id>&x <id>", f"patterns: {got}")


def prepare():
    """Settings, a profile, a game log and a log with every private value."""
    ee = HOME / "game" / "EE.log"
    ee.parent.mkdir()
    ee.write_text(f"0.1 Sys [Info]: connect {IP4} {MAIL} {PLAYER}\n"
                  "3.0 Sys [Info]: Using language: _de\n")
    settings = HOME / ".config" / "warframe-tracker" / "config.toml"
    settings.parent.mkdir(parents=True)
    settings.write_text(
        f'[profile]\naccount_id = "{ACCOUNT}"\n'
        f'[paths]\nee_log = "{ee}"\n'
        f'[capture]\nkeep_rewards_dir = "{HOME}/Pictures/{LOGIN}-rewards"\n'
        f'[hotkey]\nkey = "F8"\n')
    cfg = config.load()
    cfg.data_dir.mkdir(parents=True, exist_ok=True)
    from wft.data import db as dbq
    dbq.connect(cfg.db_path).close()
    (cfg.data_dir / "profile.json").write_text(json.dumps({"Results": [
        {"DisplayName": PLAYER + "\ue000", "AccountId": {"$oid": ACCOUNT}}]}))
    return cfg


def check_a_run(cfg) -> None:
    """Start, stderr, an error twice, a fetch, a clean end; then an unclean one."""
    folder = logfile.log_dir(cfg)
    hook, stderr = sys.excepthook, sys.stderr
    quiet = io.StringIO()
    sys.stderr = quiet
    try:
        logfile.enable(cfg)
        expect((folder / f"running-{os.getpid()}").is_file(), "no marker while running")
        print(f"warning: something at {HOME}/x for {MAIL}", file=sys.stderr)
        for _ in range(3):
            try:
                raise ValueError(f"{PLAYER} of {LOGIN}, id {ACCOUNT}, {IP4}, {HOME}/f")
            except ValueError:
                logfile.exception("task made_up failed")
        with net.recorded(f"https://api.example.net/x?playerId={ACCOUNT}", "request") as made:
            made.got(type("R", (), {"status": 200})(), b"abc")
        try:
            with net.recorded("https://api.example.net/y", "fissure board"):
                raise urllib.error.URLError("no route")
        except urllib.error.URLError:
            pass
        logfile.finish("closed (exit code 0)")
        logfile.disable()
    finally:
        sys.stderr = stderr
    text = log_text(cfg)
    expect("stderr: warning: something at ~/x for <mail>" in text,
           "a line on stderr is not in the log")
    expect(text.count("Traceback (most recent call last)") == 1,
           "the same error was written more than once")
    expect("(2 more like it)" in text, "the repeats were not counted")
    expect("fetch: request api.example.net: HTTP 200, 3 bytes" in text
           and "playerId" not in text, "the request line is wrong")
    expect("fetch: fissure board api.example.net: failed after" in text
           and "no route" in text, "the failed request is not named")
    expect("end: closed (exit code 0)" in text, "no line for the clean end")
    expect("warning: something at" in quiet.getvalue(), "stderr lost its own line")
    expect(sys.excepthook is hook, "disable() left the exception hook")
    expect(not list(folder.glob("running-*")), "the marker survived a clean end")

    # A run that dies hard: no Python traceback, only faulthandler's.
    # No core dump for a crash made on purpose (PR_SET_DUMPABLE = 0).
    code = ("import ctypes, os, sys, signal; sys.path.insert(0, %r)\n"
            "ctypes.CDLL(None).prctl(4, 0)\n"
            "from wft import config, logfile\n"
            "logfile.enable(config.load()); os.kill(os.getpid(), signal.SIGSEGV)"
            % str(ROOT))
    done = subprocess.run([sys.executable, "-c", code], capture_output=True)
    expect(done.returncode == -signal.SIGSEGV, f"the child ended {done.returncode}")
    logfile.enable(cfg)
    logfile.disable()
    text = log_text(cfg)
    expect("start: the last run did not end cleanly" in text,
           "an unclean end is not said at the next start")
    previous = folder / logfile.PREVIOUS_CRASH_FILE
    expect(previous.is_file() and "Fatal Python error" in previous.read_text(),
           "the crash trace is not kept")


def check_the_report(cfg) -> str:
    # What an older log may hold, written past the log's own blacking out.
    with open(logfile.current_file(cfg), "a") as handle:
        handle.write(f"2026-01-01 10:00:00 hotkey: F8 from {LOGIN}'s pad of {PLAYER}\n"
                     f"2026-01-01 10:00:01 error: unhandled exception\n"
                     "Traceback (most recent call last):\n"
                     f'  File "{HOME}/app.py", line 1\n'
                     f"KeyError: '{ACCOUNT} {MAIL} {IP6} /run/media/{LOGIN}/d'\n")
    path = report.write()
    text = path.read_text()
    for secret in (LOGIN, PLAYER, ACCOUNT, OTHER_ID, MAIL, IP4, IP6, str(HOME)):
        expect(secret.lower() not in text.lower(), f"the report holds {secret!r}")
    for needle in ("=== wf doctor ===", "warframe-tracker doctor - version",
                   "=== last start ===", "hotkey.key = 'F8'",
                   "profile.account_id = (set)", "game language: de",
                   "interface language: English (set by the variable",
                   "rows: ", "KeyError", "Fatal Python error", "=== crash traces ==="):
        expect(needle in text, f"the report lacks {needle!r}")
    expect("connect " not in text, "the report quotes EE.log")
    expect(path.stat().st_mode & 0o777 == 0o600, "the report is readable by others")
    return text


def check_only_five_are_kept(cfg) -> None:
    trashed = []
    real, report._trash = report._trash, lambda p: (trashed.append(p.name), p.unlink())
    try:
        for n in range(8):
            (report.report_dir(cfg) / f"report-2020010{n}-000000.txt").write_text("old")
        (report.report_dir(cfg) / "mine.txt").write_text("not ours")
        newest = report.write()
    finally:
        report._trash = real
    left = report.saved(cfg)
    expect(len(left) == report.KEEP and newest in left, f"kept {[p.name for p in left]}")
    expect("report-20200100-000000.txt" in trashed, "the oldest was not put away")
    expect((report.report_dir(cfg) / "mine.txt").is_file(), "a foreign file was taken")


def check_the_command(cfg) -> None:
    done = subprocess.run([sys.executable, str(ROOT / "bin" / "wf"), "report"],
                          capture_output=True, text=True, timeout=120)
    path = Path(done.stdout.strip() or "/nowhere")
    expect(done.returncode == 0 and path.is_file()
           and path.parent == report.report_dir(cfg),
           f"wf report: {done.returncode} {done.stdout!r} {done.stderr[-300:]!r}")
    settings = HOME / ".config" / "warframe-tracker" / "config.toml"
    kept = settings.read_text()
    settings.write_text("[broken\n")
    try:
        text = report.write().read_text()
    finally:
        settings.write_text(kept)
    expect("settings file cannot be read" in text, "a broken config stops the report")


def check_hotkey_and_overlay(cfg) -> None:
    """A press that is not acted on, and a helper that dies with a traceback."""
    from PySide6.QtCore import QCoreApplication, QEventLoop, QTimer

    from ui.overlay import client as client_mod
    from ui.workers.hotkey import HotkeyWorker

    app = QCoreApplication.instance() or QCoreApplication([])
    said: list = []
    worker = HotkeyWorker(cfg)
    worker.status.connect(said.append)
    for _ in range(5):
        worker._note_ignored("F8")
    expect(said == ["F8 pressed, not acted on: game not focused"],
           f"ignored presses said {said}")

    real = client_mod.helper_command
    client_mod.helper_command = lambda _name: (sys.executable, ["-c", "raise KeyError('boom')"])
    logfile.enable(cfg)
    try:
        helper = client_mod.OverlayClient()
        loop = QEventLoop()
        helper.stopped.connect(loop.quit)
        QTimer.singleShot(20000, loop.quit)
        helper.send({"cmd": "reward_show"})
        loop.exec()
    finally:
        client_mod.helper_command = real
        logfile.disable()
    text = log_text(cfg)
    expect("overlay: helper started" in text
           and "overlay: helper ended (exit code 1, by itself)" in text
           and "KeyError: 'boom'" in text, "the helper's end is not in the log")


def check_qt_messages_and_end_signal(cfg) -> None:
    """A Qt warning reaches the log; SIGTERM is not taken for a crash."""
    code = ("import os, signal, sys; sys.path.insert(0, %r)\n"
            "from PySide6.QtCore import QTimer, qWarning\n"
            "from PySide6.QtWidgets import QApplication\n"
            "from ui import app as app_mod\n"
            "from wft import config, logfile\n"
            "logfile.enable(config.load()); app = QApplication([])\n"
            "app_mod._watch_qt_messages(); app_mod._note_end_signals(app)\n"
            "qWarning('made up warning')\n"
            "QTimer.singleShot(100, lambda: None)\n"
            "QTimer.singleShot(0, lambda: os.kill(os.getpid(), signal.SIGTERM))\n"
            "QTimer.singleShot(15000, app.quit); app.exec()" % str(ROOT))
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, timeout=60)
    text = log_text(cfg)
    expect(done.returncode == -signal.SIGTERM, f"SIGTERM: the child ended {done.returncode}")
    expect("qt: warning: made up warning" in text, "the Qt warning is not in the log")
    expect("end: ended by SIGTERM" in text, "SIGTERM left no line")
    expect(not list(logfile.log_dir(cfg).glob("running-*")), "SIGTERM left the marker")


def main() -> int:
    try:
        check_what_is_blacked_out()
        cfg = prepare()
        check_a_run(cfg)
        check_hotkey_and_overlay(cfg)
        check_qt_messages_and_end_signal(cfg)
        check_the_report(cfg)
        check_only_five_are_kept(cfg)
        check_the_command(cfg)
    finally:
        logfile.disable()
        shutil.rmtree(SCRATCH, ignore_errors=True)
    for line in problems:
        print(f"FAIL {line}")
    print(f"report: {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
