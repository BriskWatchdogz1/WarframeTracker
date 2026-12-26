"""What the log's start block and the diagnostic report say about this machine
and its settings. No Qt at load time."""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import tomllib

from wft import gamelang, portable, uilang
from wft.paths import tilde

#: Keys whose value is never written, only whether one is set.
SECRET_KEYS = {"profile.account_id"}


def _flat(table: dict, prefix: str = "") -> dict:
    out = {}
    for key, value in table.items():
        name = f"{prefix}{key}"
        if isinstance(value, dict):
            out.update(_flat(value, name + "."))
        else:
            out[name] = value
    return out


def config_differences(cfg) -> list[str]:
    """`key = value` for every setting that differs from config.example.toml."""
    from wft import config

    with open(config._EXAMPLE, "rb") as handle:
        defaults = _flat(tomllib.load(handle))
    lines = []
    for key, value in sorted(_flat(cfg._data).items()):
        if key in defaults and defaults[key] == value:
            continue
        if key in SECRET_KEYS:
            shown = "(set)" if str(value).strip() else "(empty)"
        else:
            shown = tilde(repr(value))
            if len(shown) > 200:
                shown = shown[:200] + "..."
        lines.append(f"{key} = {shown}")
    return lines


def _os_release() -> str:
    try:
        values = platform.freedesktop_os_release()
    except OSError:
        return "os-release not readable"
    return ", ".join(f"{key}={values[key]}" for key in
                     ("ID", "VERSION_ID", "VARIANT_ID", "BUILD_ID") if values.get(key))


def _tesseract() -> str:
    path = shutil.which("tesseract")
    if not path:
        return "not found"
    try:
        done = subprocess.run([path, "--version"], capture_output=True, text=True,
                              timeout=5)
    except (OSError, subprocess.SubprocessError) as exc:
        return f"does not run ({type(exc).__name__})"
    words = (done.stdout or done.stderr).split()
    return words[1] if len(words) > 1 else "unknown"


def _versions() -> str:
    parts = [f"python {platform.python_version()}"]
    if portable.active():
        parts.append("portable download")
    try:
        import PySide6
        from PySide6.QtCore import qVersion
        parts.append(f"Qt {qVersion()}, PySide6 {PySide6.__version__}")
    except Exception as exc:  # noqa: BLE001 - a broken install is what is asked about
        parts.append(f"PySide6 not importable ({type(exc).__name__})")
    parts.append(f"tesseract {_tesseract()}")
    try:
        from wft.ocr import engine
        parts.append(f"OCR backend {engine.backend()}")
    except Exception as exc:  # noqa: BLE001
        parts.append(f"OCR backend unknown ({type(exc).__name__})")
    return ", ".join(parts)


def _hotkey(cfg) -> str:
    """The key, and which readable device can send it."""
    from wft.capture import keys

    name = str(cfg.get("hotkey.key", "") or "").strip()
    if not name:
        return "hotkey not set"
    code = keys.key_code(name)
    if code is None:
        return f"hotkey {name}: unknown key name, or python-evdev missing"
    senders, readable = [], 0
    for device in keys.key_devices():
        try:
            readable += 1
            if code in device.capabilities().get(keys.ecodes.EV_KEY, []):
                senders.append(str(device.name))
        finally:
            device.close()
    if senders:
        return f"hotkey {name}: can be sent by {', '.join(senders[:4])}"
    return f"hotkey {name}: none of the {readable} readable key device(s) sends it"


def lines(cfg) -> list[str]:
    """The start block, without the version line and the screens."""
    def env(name):
        return os.environ.get(name) or "unset"

    out = []
    for part in (
            lambda: f"system {_os_release()}, kernel {platform.release()}",
            lambda: (f"session type={env('XDG_SESSION_TYPE')}, "
                     f"desktop={env('XDG_CURRENT_DESKTOP')}, DISPLAY={env('DISPLAY')}, "
                     f"WAYLAND_DISPLAY={env('WAYLAND_DISPLAY')}, "
                     f"QT_QPA_PLATFORM={env('QT_QPA_PLATFORM')}"),
            lambda: (f"LANG={env('LANG')}, LC_ALL={env('LC_ALL')}, "
                     f"LC_MESSAGES={env('LC_MESSAGES')}"),
            _versions,
            lambda: _hotkey(cfg),
            lambda: f"interface language {uilang.current(cfg)}",
            lambda: f"game language {gamelang.current(cfg).describe()}"):
        try:
            out.append(part())
        except Exception as exc:  # noqa: BLE001 - one unreadable fact is not the start
            out.append(f"not readable: {type(exc).__name__}: {exc}")
    try:
        out += [f"setting {line}" for line in config_differences(cfg)] \
            or ["settings: all defaults"]
    except Exception as exc:  # noqa: BLE001
        out.append(f"settings not readable: {type(exc).__name__}: {exc}")
    return out


def screen_lines(app) -> list[str]:
    out = [f"window system {app.platformName()}"]
    for screen in app.screens():
        size = screen.geometry()
        ratio = screen.devicePixelRatio()
        out.append(f"screen {screen.name()} {size.width()}x{size.height()} "
                   f"at {size.x()},{size.y()}, scale {ratio:g}")
    return out
