"""What is blacked out of the text the tracker writes for other people.

One place for both the log files and the diagnostic report. The log files get
`patterns` (ids, mail and IP addresses; no file is read for it); the report
goes through a `Redactor`, which also knows the login name, the account id and
the player name of this machine.
"""
from __future__ import annotations

import ipaddress
import json
import os
import re

from wft.paths import tilde

_ID = re.compile(r"(?<![0-9A-Za-z])[0-9a-fA-F]{24}(?![0-9A-Za-z])")
_PLAYER_ID = re.compile(r"(playerId=)(?!<)[^&\s\"']+", re.IGNORECASE)
_MAIL = re.compile(r"[\w.+\-]+@[\w\-]+(?:\.[\w\-]+)+")
_BYTE = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
# Not after "version ": a release number may have four parts.
_IPV4 = re.compile(rf"(?<![\w.])(?<!version ){_BYTE}(?:\.{_BYTE}){{3}}(?!\.?\w)")
_IPV6 = re.compile(r"(?<![\w:.])[0-9A-Fa-f]{0,4}(?::[0-9A-Fa-f]{0,4}){2,7}(?![\w:])")


def _ipv6(match: re.Match) -> str:
    text = match.group(0)
    if text.strip(":") == "":
        return text
    try:
        ipaddress.IPv6Address(text)
    except ValueError:
        return text
    return "<ip>"


def patterns(text: str) -> str:
    """Ids, mail addresses and IP addresses blacked out."""
    text = _PLAYER_ID.sub(r"\1<id>", text)
    text = _ID.sub("<id>", text)
    text = _MAIL.sub("<mail>", text)
    text = _IPV4.sub("<ip>", text)
    return _IPV6.sub(_ipv6, text)


def _logins() -> list[str]:
    names = [os.environ.get("USER", ""), os.environ.get("LOGNAME", ""),
             os.path.basename(os.path.expanduser("~").rstrip("/"))]
    try:
        import pwd
        names.append(pwd.getpwuid(os.getuid()).pw_name)
    except (ImportError, KeyError):
        pass
    return names


def _profile_names(cfg) -> tuple[list[str], list[str]]:
    """(account ids, player names) as the saved profile holds them."""
    ids: list[str] = []
    names: list[str] = []
    try:
        from wft.profile import fetch, mastery
        data = mastery.load_profile(str(cfg.data_dir_path() / fetch.PROFILE_FILE))
        entry = data["Results"][0]
        # The name can end in a sign for the platform.
        names.append(re.sub(r"[^\w.\-]+$", "", str(entry.get("DisplayName") or "")))
        account = entry.get("AccountId")
        if isinstance(account, dict):
            account = account.get("$oid")
        ids.append(str(account or ""))
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError):
        pass
    return ids, names


class Redactor:
    def __init__(self, cfg=None):
        ids, players = [], []
        if cfg is not None:
            ids, players = _profile_names(cfg)
            ids.append(str(cfg.get("profile.account_id", "") or ""))
        self._secrets: list[tuple[re.Pattern, str]] = []
        for values, instead, shortest in ((ids, "<id>", 6), (players, "<player>", 2),
                                          (_logins(), "<user>", 2)):
            for value in sorted({v.strip() for v in values}, key=len, reverse=True):
                if len(value) >= shortest and value != "root":
                    self._secrets.append((re.compile(
                        rf"(?<![A-Za-z0-9]){re.escape(value)}(?![A-Za-z0-9])",
                        re.IGNORECASE), instead))

    def line(self, text: str) -> str:
        text = tilde(text)
        for pattern, instead in self._secrets:
            text = pattern.sub(instead, text)
        return patterns(text)

    def text(self, text: str) -> str:
        return "\n".join(self.line(line) for line in text.split("\n"))
