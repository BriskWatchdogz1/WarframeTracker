#!/usr/bin/env python3
"""Drive the tracker's window by hand, without a screen.

For a tester, a person or an agent, who wants to click through the real
interface and look at it. The window runs unseen, with its data, settings and
home in one folder of its own, and each command below does one thing to it.

    drive_ui.py start [--data copy|empty] [--language en|de|fr|es|it|pt|pl|tr] [--size 1600x900]
                                    --language is the language of the system
                                    the window finds, as on a user's machine
    drive_ui.py shot [NAME]         a picture of everything that is open
    drive_ui.py list [all]          what can be pressed, with the place to click
    drive_ui.py what X Y            what is at that place: kind, text, tooltip
    drive_ui.py click X Y [right|double]
    drive_ui.py key KEYS            "Tab", "Shift+Tab", "Return", "Escape", "Ctrl+A"
    drive_ui.py type TEXT           into whatever has the keyboard
    drive_ui.py wheel X Y STEPS     negative steps scroll down
    drive_ui.py resize W H
    drive_ui.py wait MILLISECONDS
    drive_ui.py log                 what the program wrote since the last `log`
    drive_ui.py stop [remove]       close the window; `remove` deletes the folder

Places are pixels of the picture `shot` writes: the main window's top left
corner is 0,0, and a dialog, list or menu that is open lies over it in the same
picture. A click goes to what is on top at that place, as on a real screen: with
a dialog open, a click on the window behind it is refused, and a click beside an
open list closes the list.

The folder is `$WFT_DRIVE`, by default `wft-drive` in the temporary folder.
`start` keeps what an earlier run left there, so closing the window and starting
it again is a restart of the same installation; `stop remove` ends that.

What keeps this away from the user's own tracker and screen:

- the program is started without a network (`unshare -rn`), so no press of a
  button reaches a game or market server; without `unshare` it does not start;
- home, settings, data, cache and the temporary folder all lie in the folder,
  the data a copy read from the configured database (`--data copy`) or none
  (`--data empty`, a first start);
- no display is passed on, so nothing can draw on the real screen, and the
  overlay helper and desktop notifications are replaced;
- the real keyboard and mouse are not opened: choosing a hotkey waits for a key
  that cannot come, so only its texts and its way out can be looked at;
- `xdg-open`, `notify-send`, `pkexec` and `sudo` are stand-ins that only write
  a line to `external-calls.log`, which `log` shows.

Whoever starts it decides the load: `nice` and `taskset` in front of `start`
carry over to the window's process.
"""
from __future__ import annotations

import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(os.environ.get("WFT_DRIVE_ROOT")
                    or pathlib.Path(__file__).resolve().parents[2])
MARKER = ".wft-drive"
STAND_INS = {"xdg-open": 0, "notify-send": 0, "pkexec": 1, "sudo": 1}
SYSTEMS = {"en": "en_US.UTF-8", "de": "de_DE.UTF-8", "fr": "fr_FR.UTF-8",
           "es": "es_ES.UTF-8", "it": "it_IT.UTF-8", "pt": "pt_BR.UTF-8",
           "pl": "pl_PL.UTF-8", "tr": "tr_TR.UTF-8"}
LARGEST = 1900      # a picture stays readable at one glance below this
ACTIONS = ("click", "key", "type", "wheel", "resize")


def drive_folder() -> pathlib.Path:
    chosen = os.environ.get("WFT_DRIVE")
    return pathlib.Path(chosen) if chosen else pathlib.Path(tempfile.gettempdir()) / "wft-drive"


# ---------------------------------------------------------------- the commands

def ask(command: str, *args, wait: float = 180.0) -> dict:
    """One request to the running window, one answer."""
    path = drive_folder() / "control.sock"
    line = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    line.settimeout(wait)
    try:
        line.connect(str(path))
    except OSError as exc:
        raise SystemExit(f"no window is running in {drive_folder()} ({exc}); "
                         f"`drive_ui.py start` first") from exc
    line.sendall((json.dumps({"command": command, "args": list(args)}) + "\n").encode())
    answer = b""
    try:
        while not answer.endswith(b"\n"):
            piece = line.recv(65536)
            if not piece:
                break
            answer += piece
    except socket.timeout:
        raise SystemExit(f"the window did not answer within {wait:.0f} s; it hangs")
    finally:
        line.close()
    if not answer:
        raise SystemExit("the window closed without an answer; see `program.err` "
                         f"in {drive_folder()}")
    return json.loads(answer)


def running() -> bool:
    path = drive_folder() / "control.sock"
    if not path.exists():
        return False
    probe = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        probe.connect(str(path))
    except OSError:
        return False
    finally:
        probe.close()
    return True


def show(answer: dict) -> None:
    for key, value in answer.items():
        if isinstance(value, list):
            for entry in value:
                print(entry)
        elif isinstance(value, str) and "\n" in value:
            print(f"{key}:")
            print(value.rstrip("\n"))
        else:
            print(f"{key}: {value}")


def start(arguments: list[str]) -> int:
    options = {"--data": "copy", "--language": "en", "--size": "1600x900"}
    while arguments:
        name = arguments.pop(0)
        if name not in options or not arguments:
            raise SystemExit(f"start: unknown or incomplete option {name!r}")
        options[name] = arguments.pop(0)
    if options["--data"] not in ("copy", "empty"):
        raise SystemExit("start: --data is copy or empty")
    if options["--language"] not in SYSTEMS:
        raise SystemExit(f"start: --language is one of {', '.join(SYSTEMS)}")
    if running():
        raise SystemExit(f"a window is already running in {drive_folder()}; "
                         f"`drive_ui.py stop` first")
    unshare = shutil.which("unshare")
    if not unshare or subprocess.run([unshare, "-rn", "true"],
                                     capture_output=True).returncode:
        raise SystemExit("cannot start without a network (unshare -rn is not "
                         "available); not started, because the buttons would "
                         "reach real servers")

    folder = drive_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / MARKER).touch()
    for part in ("home", "config", "data", "cache", "run", "tmp", "bin", "shots"):
        (folder / part).mkdir(exist_ok=True)
    (folder / "run").chmod(0o700)
    stale = folder / "control.sock"
    if stale.exists():
        stale.unlink()
    for name, result in STAND_INS.items():
        stand_in = folder / "bin" / name
        stand_in.write_text(
            "#!/bin/sh\n"
            f"printf '%s\\n' \"{name} $*\" >> \"$WFT_DRIVE/external-calls.log\"\n"
            f"exit {result}\n")
        stand_in.chmod(0o755)

    source = ""
    if options["--data"] == "copy":
        # Asked with the caller's own environment, before anything points at
        # the folder: this is the one look at the real settings, read only.
        sys.path.insert(0, str(ROOT))
        from wft import config as config_mod
        source = os.environ.get("WFT_TEST_DATABASE") or str(config_mod.load().db_path)
        if not pathlib.Path(source).exists():
            raise SystemExit(f"no database to copy at {source}; use --data empty")

    environment = dict(os.environ)
    for name in ("DISPLAY", "WAYLAND_DISPLAY", "XAUTHORITY",
                 "DBUS_SESSION_BUS_ADDRESS", "WFT_TEST_DATABASE",
                 "WFT_UI_LANGUAGE", "LC_ALL", "LC_MESSAGES"):
        environment.pop(name, None)
    environment.update({
        "WFT_DRIVE": str(folder), "WFT_DRIVE_ROOT": str(ROOT),
        "WFT_DRIVE_SOURCE": source,
        "HOME": str(folder / "home"),
        "XDG_CONFIG_HOME": str(folder / "config"),
        "XDG_DATA_HOME": str(folder / "data"),
        "XDG_CACHE_HOME": str(folder / "cache"),
        "XDG_RUNTIME_DIR": str(folder / "run"),
        "TMPDIR": str(folder / "tmp"),
        "PATH": f"{folder / 'bin'}:{environment.get('PATH', '/usr/bin')}",
        "QT_QPA_PLATFORM": "offscreen",
        # The system's language, not a forced one: the tracker's own setting
        # stays on "Automatic" and can be changed in Settings as a user would.
        "LANG": SYSTEMS[options["--language"]],
        "LANGUAGE": options["--language"],
    })
    with open(folder / "program.out", "ab") as out, \
            open(folder / "program.err", "ab") as err:
        process = subprocess.Popen(
            [unshare, "-rn", sys.executable, str(pathlib.Path(__file__).resolve()),
             "serve", options["--size"]],
            env=environment, cwd=str(ROOT), stdin=subprocess.DEVNULL,
            stdout=out, stderr=err, start_new_session=True)
    began = time.monotonic()
    while time.monotonic() - began < 120:
        if running():
            print(f"folder: {folder}")
            print(f"window: {options['--size']}, language {options['--language']}, "
                  f"data {options['--data']}, no network")
            print(f"ready after {time.monotonic() - began:.1f} s")
            return 0
        if process.poll() is not None:
            break
        time.sleep(0.2)
    print(f"the window did not come up; the end of {folder / 'program.err'}:")
    print("".join((folder / "program.err").read_text(errors="replace")
                  .splitlines(keepends=True)[-30:]))
    return 1


def stop(arguments: list[str]) -> int:
    folder = drive_folder()
    if running():
        show(ask("stop"))
        began = time.monotonic()
        while running() and time.monotonic() - began < 10:
            time.sleep(0.1)
    else:
        print("no window was running")
    if arguments[:1] == ["remove"]:
        if not (folder / MARKER).exists():
            raise SystemExit(f"{folder} was not made by this script; left alone")
        shutil.rmtree(folder)
        print(f"removed {folder}")
    return 0


def client(command: str, arguments: list[str]) -> int:
    if command == "start":
        return start(arguments)
    if command == "stop":
        return stop(arguments)
    numbers = {"what": 2, "click": 2, "wheel": 3, "resize": 2, "wait": 1}
    sent: list = list(arguments)
    for index in range(min(numbers.get(command, 0), len(sent))):
        sent[index] = int(sent[index])
    if command == "type":
        sent = [" ".join(arguments)]
    answer = ask(command, *sent)
    show(answer)
    if command in ACTIONS and "error" not in answer and "refused" not in answer:
        # The action itself runs after the answer. The next request is answered
        # when the program is free again, so the time until then is the time
        # the user would have waited.
        began = time.monotonic()
        after = ask("settle")
        waited = time.monotonic() - began
        print(f"program free again after {waited:.2f} s")
        show(after)
    return 1 if "error" in answer else 0


# ------------------------------------------------------------------ the window

def serve(size: str) -> int:
    folder = pathlib.Path(os.environ["WFT_DRIVE"])
    sys.path.insert(0, str(ROOT))
    import re
    import sqlite3

    from PySide6.QtCore import QEvent, QObject, QPoint, QPointF, QRect, Qt, QTimer
    from PySide6.QtGui import (QColor, QContextMenuEvent, QImage, QKeyEvent,
                               QKeySequence,
                               QPainter, QWheelEvent)
    from PySide6.QtNetwork import QLocalServer
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import (QAbstractButton, QAbstractItemView,
                                   QAbstractSpinBox, QApplication, QCheckBox,
                                   QComboBox, QHeaderView, QLabel, QLineEdit,
                                   QListWidget, QMenu, QRadioButton, QSlider,
                                   QTabBar,
                                   QTableView, QWidget)

    from wft import config as config_mod
    cfg = config_mod.load()
    source = os.environ.get("WFT_DRIVE_SOURCE", "")
    if source and not cfg.db_path.exists():
        cfg.db_path.parent.mkdir(parents=True, exist_ok=True)
        live = sqlite3.connect(f"file:{source}?mode=ro", uri=True)
        copy = sqlite3.connect(cfg.db_path)
        live.backup(copy)
        copy.close()
        live.close()

    app = QApplication(sys.argv[:1])

    def external(*words) -> None:
        with open(folder / "external-calls.log", "a") as record:
            record.write(" ".join(str(word) for word in words) + "\n")

    # Nothing of this run may appear on the real screen.
    from ui import notify
    notify.set_sender(lambda summary, body="": external("notification:", summary, "|", body))
    from ui.overlay import client as client_mod
    client_mod.helper_command = lambda _name: (sys.executable, [
        "-c", "import sys; sys.stderr.write('overlay helper replaced: no screen\\n'); "
              "sys.exit(1)"])
    from ui.overlay import rewards as rewards_mod
    rewards_mod.RewardOverlay.finder = lambda self: None

    # The real keyboard and mouse are the user's: choosing a hotkey here waits
    # for a key that never comes, instead of taking one the user presses.
    from wft.capture import keys as keys_mod
    keys_mod.key_devices = lambda skip=frozenset(): iter(())
    keys_mod.pointer_devices = lambda skip=frozenset(): iter(())

    from ui import app as app_mod
    from wft import logfile
    logfile.enable(cfg)
    watch = getattr(app_mod, "_watch_qt_messages", None)
    if watch is not None:
        watch()
    _app, window = app_mod.build_application(cfg, app_mod.start_page_for(cfg, None))
    width, _x, height = size.partition("x")
    window.move(0, 0)
    window.resize(min(int(width), LARGEST), min(int(height), LARGEST))
    window.show()
    window.activateWindow()

    POPUPS = (Qt.WindowType.Popup, Qt.WindowType.ToolTip)

    class Driver(QObject):
        def __init__(self):
            super().__init__()
            self.shots = len(list((folder / "shots").glob("*.png")))
            self.read_to: dict[str, int] = {}
            self.errors_to = self._size(folder / "program.err")
            self.clicked = None
            self.server = QLocalServer(self)
            QLocalServer.removeServer(str(folder / "control.sock"))
            if not self.server.listen(str(folder / "control.sock")):
                raise SystemExit(f"cannot listen: {self.server.errorString()}")
            self.server.newConnection.connect(self._accept)

        # -- the line to the commands

        def _accept(self):
            while self.server.hasPendingConnections():
                line = self.server.nextPendingConnection()
                line.readyRead.connect(lambda line=line: self._read(line))

        def _read(self, line):
            if not line.canReadLine():
                return
            request = json.loads(bytes(line.readLine().data()).decode())
            try:
                handler = getattr(self, "do_" + request["command"], None)
                if handler is None:
                    answer = {"error": f"unknown command {request['command']!r}"}
                else:
                    answer = handler(line, *request.get("args", []))
            except Exception as exc:  # noqa: BLE001 - said to the caller, not fatal
                answer = {"error": f"{type(exc).__name__}: {exc}"}
            if answer is not None:
                self._send(line, answer)

        @staticmethod
        def _send(line, answer: dict):
            line.write((json.dumps(answer) + "\n").encode())
            line.flush()
            line.disconnectFromServer()

        # -- what is open, and where

        def tops(self) -> list:
            open_now = [w for w in QApplication.topLevelWidgets()
                        if w.isVisible() and w.width() > 1 and w.height() > 1]

            def rank(widget) -> int:
                if widget is window:
                    return 0
                return 2 if widget.windowType() in POPUPS else 1
            return sorted(open_now, key=rank)

        def place(self, widget) -> QRect:
            origin = window.mapToGlobal(QPoint(0, 0))
            return QRect(widget.mapToGlobal(QPoint(0, 0)) - origin, widget.size())

        def tidy(self):
            """A dialog that came up left of or above the window is moved onto
            it, so every place has coordinates from 0."""
            for widget in self.tops()[1:]:
                if widget.windowType() in POPUPS:
                    continue
                at = self.place(widget)
                if at.left() < 0 or at.top() < 0:
                    origin = window.mapToGlobal(QPoint(0, 0))
                    widget.move(origin + QPoint(max(at.left(), 0), max(at.top(), 0)))

        def target(self, x: int, y: int):
            point = QPoint(x, y)
            for widget in reversed(self.tops()):
                at = self.place(widget)
                if at.contains(point):
                    local = point - at.topLeft()
                    child = widget.childAt(local) or widget
                    return widget, child, child.mapFrom(widget, local)
            return None, None, None

        @staticmethod
        def words(text: str, limit: int = 140) -> str:
            plain = re.sub(r"<[^>]+>", " ", text or "")
            plain = re.sub(r"\s+", " ", plain).strip()
            return plain if len(plain) <= limit else plain[:limit - 1] + "…"

        def name_of(self, widget) -> str:
            kind = type(widget).__name__
            text = ""
            reader = getattr(widget, "text", None)
            if callable(reader):
                try:
                    text = reader()
                except TypeError:
                    text = ""
            if not text and isinstance(widget, QComboBox):
                text = widget.currentText()
            title = widget.windowTitle() if widget.isWindow() else ""
            said = self.words(text or title)
            return f"{kind} {said!r}" if said else kind

        # -- looking

        def do_shot(self, _line, name: str = ""):
            self.tidy()
            tops = self.tops()
            bounds = QRect(QPoint(0, 0), window.size())
            for widget in tops[1:]:
                bounds = bounds.united(self.place(widget))
            bounds = bounds.intersected(QRect(0, 0, LARGEST, LARGEST))
            picture = QImage(bounds.right() + 1, bounds.bottom() + 1,
                             QImage.Format.Format_RGB32)
            picture.fill(QColor(70, 70, 70))
            painter = QPainter(picture)
            for widget in tops:
                painter.drawPixmap(self.place(widget).topLeft(), widget.grab())
            painter.end()
            self.shots += 1
            safe = re.sub(r"[^A-Za-z0-9_-]+", "-", name).strip("-")
            path = folder / "shots" / f"{self.shots:03d}{'-' + safe if safe else ''}.png"
            picture.save(str(path))
            open_windows = []
            for widget in tops:
                at = self.place(widget)
                open_windows.append(
                    f"  open: {self.name_of(widget)} at {at.left()},{at.top()} "
                    f"size {at.width()}x{at.height()}")
            return {"picture": str(path),
                    "size": f"{picture.width()}x{picture.height()}",
                    "windows": open_windows}

        def entries(self, widget, everything: bool):
            """(kind, text, rectangle in `host`, enabled, host) for one widget."""
            on = widget.isEnabled()
            if isinstance(widget, QTabBar):
                for index in range(widget.count()):
                    mark = "  (shown now)" if index == widget.currentIndex() else ""
                    yield ("tab", widget.tabText(index) + mark, widget.tabRect(index),
                           on and widget.isTabEnabled(index), widget)
            elif isinstance(widget, QHeaderView):
                model = widget.model()
                if model is None:
                    return
                across = widget.orientation() == Qt.Orientation.Horizontal
                for index in range(widget.count()):
                    if widget.isSectionHidden(index) or not across:
                        continue
                    text = model.headerData(index, widget.orientation())
                    yield ("column", str(text or ""),
                           QRect(widget.sectionViewportPosition(index), 0,
                                 widget.sectionSize(index), widget.height()),
                           on, widget.viewport())
            elif isinstance(widget, (QCheckBox, QRadioButton)):
                box = "[x] " if widget.isChecked() else "[ ] "
                yield ("checkbox", box + widget.text(), widget.rect(), on, widget)
            elif isinstance(widget, QAbstractButton):
                text = (widget.text().replace("&", "") or widget.toolTip()
                        or widget.accessibleName())
                yield ("button", text or "(no text)", widget.rect(), on, widget)
            elif isinstance(widget, QComboBox):
                yield ("list", f"{widget.currentText()}   [{widget.count()} entries]",
                       widget.rect(), on, widget)
            elif isinstance(widget, QAbstractSpinBox):
                yield ("number", widget.text(), widget.rect(), on, widget)
            elif isinstance(widget, QLineEdit):
                if isinstance(widget.parent(), (QAbstractSpinBox, QComboBox)):
                    return
                text = widget.text() or f"(empty; hint: {widget.placeholderText()})"
                yield ("field", text, widget.rect(), on, widget)
            elif isinstance(widget, QSlider):
                yield ("slider", f"{widget.value()} of {widget.minimum()}"
                                 f"–{widget.maximum()}", widget.rect(), on, widget)
            elif isinstance(widget, QListWidget):
                for row in range(widget.count()):
                    item = widget.item(row)
                    mark = "  (chosen)" if item.isSelected() else ""
                    yield ("entry", item.text() + mark, widget.visualItemRect(item),
                           on, widget.viewport())
            elif isinstance(widget, QMenu):
                for action in widget.actions():
                    if action.isSeparator() or not action.isVisible():
                        continue
                    mark = ""
                    if action.isCheckable():
                        mark = "[x] " if action.isChecked() else "[ ] "
                    yield ("entry", mark + action.text().replace("&", ""),
                           widget.actionGeometry(action),
                           on and action.isEnabled(), widget)
            elif (isinstance(widget, QAbstractItemView)
                  and isinstance(widget.window(), QWidget)
                  and widget.window().windowType() in POPUPS):
                # The open list of a drop-down: its rows are the choices.
                model = widget.model()
                for row in range(model.rowCount() if model is not None else 0):
                    index = model.index(row, 0)
                    mark = "  (chosen)" if index == widget.currentIndex() else ""
                    yield ("entry", str(index.data() or "") + mark,
                           widget.visualRect(index), on, widget.viewport())
            elif isinstance(widget, QTableView):
                model = widget.model()
                if model is not None:
                    yield ("table", f"{model.rowCount()} rows, {model.columnCount()} "
                                    f"columns", widget.rect(), on, widget)
            elif everything and isinstance(widget, QLabel) and widget.text():
                yield ("text", widget.text(), widget.rect(), on, widget)

        def do_list(self, _line, scope: str = ""):
            self.tidy()
            rows = []
            for top in self.tops():
                base = self.place(top).topLeft()
                rows.append(f"in {self.name_of(top)}:")
                for widget in [top, *top.findChildren(QWidget)]:
                    if not widget.isVisible():
                        continue
                    for kind, text, where, on, host in self.entries(widget, scope == "all"):
                        seen = host.visibleRegion().boundingRect().intersected(where)
                        if seen.isEmpty():
                            continue
                        centre = host.mapTo(top, seen.center()) + base
                        rows.append(f"  {kind:8} {centre.x():5},{centre.y():<5} "
                                    f"{'' if on else '(disabled) '}{self.words(text)}")
            return {"controls": rows}

        def do_what(self, _line, x: int, y: int):
            self.tidy()
            top, child, pos = self.target(x, y)
            if top is None:
                return {"nothing": f"no window at {x},{y}"}
            answer = {"window": self.name_of(top), "control": self.name_of(child),
                      "enabled": child.isEnabled(),
                      "size": f"{child.width()}x{child.height()}"}
            tip = child.toolTip()
            view = child.parent() if isinstance(child.parent(), QAbstractItemView) else None
            if view is not None:
                index = view.indexAt(pos)
                if index.isValid():
                    answer["cell"] = self.words(str(index.data() or ""))
                    tip = str(index.data(Qt.ItemDataRole.ToolTipRole) or "") or tip
            if tip:
                answer["tooltip"] = self.words(tip, 400)
            return answer

        # -- acting; each runs after its answer, so a dialog that waits for the
        #    user does not hold the answer back

        def do_click(self, _line, x: int, y: int, how: str = ""):
            self.tidy()
            top, child, pos = self.target(x, y)
            if top is None:
                return {"error": f"no window at {x},{y}"}
            popup = QApplication.activePopupWidget()
            if popup is not None and top.windowType() not in POPUPS:
                QTimer.singleShot(0, popup.close)
                return {"done": "closed the open list or menu; a click beside it "
                                "does that and nothing else"}
            modal = QApplication.activeModalWidget()
            if (modal is not None and top is not modal
                    and top.windowType() not in POPUPS):
                return {"refused": f"{self.name_of(modal)} is open and takes every "
                                   f"click until it is closed"}
            if not child.isEnabled():
                return {"refused": f"{self.name_of(child)} is disabled; a click "
                                   f"does nothing"}
            button = Qt.MouseButton.RightButton if how == "right" else Qt.MouseButton.LeftButton

            taker = child
            while taker is not None and taker.focusPolicy() == Qt.FocusPolicy.NoFocus:
                taker = taker.parentWidget()
            self.clicked = taker

            def act():
                QTest.mouseMove(child, pos)
                if how == "double":
                    QTest.mouseDClick(child, button, Qt.KeyboardModifier.NoModifier, pos)
                else:
                    QTest.mouseClick(child, button, Qt.KeyboardModifier.NoModifier, pos)
                if how == "right":
                    QApplication.postEvent(child, QContextMenuEvent(
                        QContextMenuEvent.Reason.Mouse, pos, child.mapToGlobal(pos)))
            QTimer.singleShot(0, act)
            return {"done": f"{how or 'left'} click on {self.name_of(child)} "
                            f"in {self.name_of(top)}"}

        def keyboard(self):
            """What has the keyboard. Without a real screen a window is not
            always made the active one, so the control clicked last gets the
            keyboard back when nothing else holds it."""
            holder = QApplication.focusWidget() or QApplication.activePopupWidget()
            if holder is None:
                clicked = self.clicked
                try:
                    usable = clicked is not None and clicked.isVisible()
                except RuntimeError:      # deleted with its dialog
                    usable = False
                if usable:
                    clicked.window().activateWindow()
                    clicked.setFocus()
                    holder = clicked
            return holder or QApplication.activeModalWidget() or window

        def do_key(self, _line, keys: str):
            sequence = QKeySequence(keys)
            if sequence.count() != 1:
                return {"error": f"not one key: {keys!r} (for example Tab, "
                                 f"Shift+Tab, Return, Escape, Space, Ctrl+A)"}
            combination = sequence[0]
            holder = self.keyboard()
            QTimer.singleShot(0, lambda: QTest.keyClick(
                holder, combination.key(), combination.keyboardModifiers()))
            return {"done": f"{sequence.toString()} to {self.name_of(holder)}"}

        def do_type(self, _line, text: str):
            holder = self.keyboard()

            def act():
                for letter in text:
                    for kind in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
                        QApplication.sendEvent(holder, QKeyEvent(
                            kind, 0, Qt.KeyboardModifier.NoModifier, letter))
            QTimer.singleShot(0, act)
            return {"done": f"typed {text!r} into {self.name_of(holder)}"}

        def do_wheel(self, _line, x: int, y: int, steps: int):
            self.tidy()
            top, child, pos = self.target(x, y)
            if top is None:
                return {"error": f"no window at {x},{y}"}
            QApplication.postEvent(child, QWheelEvent(
                QPointF(pos), QPointF(child.mapToGlobal(pos)), QPoint(0, 0),
                QPoint(0, steps * 120), Qt.MouseButton.NoButton,
                Qt.KeyboardModifier.NoModifier, Qt.ScrollPhase.NoScrollPhase, False))
            return {"done": f"wheel {steps} step(s) over {self.name_of(child)}"}

        def do_resize(self, _line, wide: int, high: int):
            window.resize(min(wide, LARGEST), min(high, LARGEST))
            return {"done": f"asked for {min(wide, LARGEST)}x{min(high, LARGEST)}; "
                            f"the window is {window.width()}x{window.height()}"}

        def do_wait(self, line, milliseconds: int):
            pause = max(0, min(int(milliseconds), 60000))
            QTimer.singleShot(pause, lambda: self._send(line, {"done": f"waited {pause} ms"}))
            return None

        def do_settle(self, line):
            """Answered a moment after the queued action ran: what the program
            wrote to its error output since the last action."""
            def answer():
                path = folder / "program.err"
                text = self._since(path, self.errors_to)
                self.errors_to = self._size(path)
                self._send(line, {"error output": text} if text.strip()
                           else {"error output": "nothing new"})
            QTimer.singleShot(150, answer)
            return None

        # -- what the program wrote

        @staticmethod
        def _size(path: pathlib.Path) -> int:
            return path.stat().st_size if path.exists() else 0

        @staticmethod
        def _since(path: pathlib.Path, offset: int, limit: int = 6000) -> str:
            if not path.exists():
                return ""
            with open(path, "rb") as handle:
                handle.seek(offset)
                text = handle.read().decode(errors="replace")
            return text if len(text) <= limit else "[…]\n" + text[-limit:]

        def do_log(self, _line):
            answer = {}
            files = [folder / "program.err", folder / "program.out",
                     folder / "external-calls.log",
                     *sorted((folder / "data").glob("**/logs/*.log"))]
            for path in files:
                key = str(path)
                text = self._since(path, self.read_to.get(key, 0))
                self.read_to[key] = self._size(path)
                if text.strip():
                    answer[str(path.relative_to(folder))] = text
            return answer or {"log": "nothing new in any of the program's files"}

        def do_stop(self, _line):
            def end():
                window.close()
                app.quit()
            QTimer.singleShot(50, end)
            # A dialog waiting for an answer keeps its own loop alive.
            QTimer.singleShot(2000, lambda: os._exit(0))
            return {"done": "closing the window"}

    driver = Driver()   # noqa: F841 - kept alive for the event loop
    return app.exec()


def main(arguments: list[str]) -> int:
    if not arguments or arguments[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    if arguments[0] == "serve":
        return serve(arguments[1])
    return client(arguments[0], arguments[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
