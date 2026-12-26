"""Looking for a newer release of the tool, once a day at most.

One GET on the release address in the config (`updates.url`, GitHub's "latest
release" of the public repository): the tag and the release page come back, and
that is all that is read. Nothing is downloaded or installed; the tool only says
that a newer version exists and where to find it. The rules are those of the
profile fetch and hold here for the same reason:

- one request, no second attempt, the tool's user agent, `fetch.TIMEOUT`;
- at most 1 automatic request per `fetch.INTERVAL`, counted from the newest
  request of any kind (the button counts too), a failed one included, so a 403,
  a 429 or a missing release is answered with a day's wait, not another try;
- every request is a row in `fetch_log` (job `update`), which is also where the
  schedule is read from, so it survives a restart and each user counts for
  himself;
- a failure is a result, never an exception: no network, a refusal, no release
  published yet (404) and an answer that is not the expected JSON all end in
  `kind == "failed"` and change nothing.

No Qt here. The network half (`check`) touches no database; the database half
(`finish`) runs on the GUI thread, like the profile fetch.
"""
from __future__ import annotations

import json
import re
import sqlite3
from datetime import datetime
from urllib.parse import unquote, urlsplit

from wft import whatsnew
from wft.i18n import error_text, msg
from wft.profile import fetch

JOB = "update"
#: The largest answer read; a release with its notes is a few KiB.
MAX_BYTES = 4 << 20
LATEST_KEY = "update_latest_version"
URL_KEY = "update_latest_url"

_TAG = re.compile(r"^[vV]?(\d+(?:\.\d+)*)$")
_API_REPOSITORY = re.compile(r"^/repos/([\w.-]+)/([\w.-]+)/releases/latest/?$")


def url(cfg) -> str:
    return str(cfg.get("updates.url", "") or "").strip()


def enabled(cfg) -> bool:
    """The automatic check: the switch is on and there is an address to ask."""
    return bool(cfg.get("updates.auto_check", True)) and bool(url(cfg))


def is_release_page(source: str, page: str) -> bool:
    """Whether `page` may be shown as a link when `source` was asked.

    For GitHub's "latest release" address: a page of that repository on
    github.com. For any other address: a page on the same host. Https only,
    without user name or port.
    """
    if not page.isascii() or any(c <= " " or c == "\\" for c in page):
        return False
    try:
        asked, shown = urlsplit(source), urlsplit(page)
    except ValueError:
        return False
    # The whole network location is compared, so "user@" and ":port" fail.
    if shown.scheme != "https" or not asked.hostname:
        return False
    host = shown.netloc.lower()
    repository = _API_REPOSITORY.match(asked.path)
    if asked.hostname != "api.github.com" or repository is None:
        return host == asked.hostname
    segments = unquote(shown.path).split("/")
    if "." in segments or ".." in segments:
        return False  # a browser would walk out of the repository
    owner, name = repository.groups()
    return (host == "github.com"
            and shown.path.casefold().startswith(f"/{owner}/{name}/".casefold()))


def parse(body: bytes, source: str) -> tuple[str, str]:
    """(version, release page) out of the answer; ValueError when it is not one.

    `source` is the address that was asked: it says which pages may be linked.
    """
    try:
        data = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError(msg("the answer is not JSON")) from exc
    if not isinstance(data, dict):
        raise ValueError(msg("the answer is not a release"))
    match = _TAG.match(str(data.get("tag_name", "")).strip())
    if match is None:
        raise ValueError(msg("the release has no version number as its tag"))
    page = str(data.get("html_url", "")).strip()
    if not is_release_page(source, page):
        raise ValueError(msg("the release has no web address of this project"))
    return match.group(1), page


def is_newer(latest: str, current: str) -> bool:
    try:
        return whatsnew.is_newer(latest, current)
    except ValueError:
        return False


def check(cfg, current: str) -> dict:
    """The request and the comparison. Never raises, no database.

    {'kind': 'newer'|'current'|'failed', 'status', 'version', 'url', 'message'}
    """
    source = url(cfg)
    got = fetch.request(source, MAX_BYTES)
    if got.status != 200:
        message = got.error or f"HTTP {got.status}"
        if got.status == 404:
            message = msg("no release is published yet")
        return {"kind": "failed", "status": got.status, "version": "",
                "url": "", "message": message}
    try:
        version, page = parse(got.body, source)
    except ValueError as exc:
        return {"kind": "failed", "status": got.status, "version": "",
                "url": "", "message": error_text(exc)}
    if is_newer(version, current):
        return {"kind": "newer", "status": got.status, "version": version,
                "url": page,
                "message": msg("version {version} is available", version=version)}
    return {"kind": "current", "status": got.status, "version": version,
            "url": page,
            "message": msg("up to date (latest release {version})",
                           version=version)}


def finish(connection: sqlite3.Connection, result: dict, kind: str,
           at: datetime, row_id: int | None = None) -> dict:
    """Remember what the answer said and log the request.

    A newer release is kept in `meta` so the notice survives a restart; an
    answer that is not newer clears it (the installed version caught up); a
    failure leaves it as it was.
    """
    if result["kind"] == "newer":
        for key, value in ((LATEST_KEY, result["version"]), (URL_KEY, result["url"])):
            connection.execute(
                "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)", (key, value))
        connection.commit()
    elif result["kind"] == "current":
        connection.execute("DELETE FROM meta WHERE key IN (?, ?)", (LATEST_KEY, URL_KEY))
        connection.commit()
    if row_id is None:
        fetch.record(connection, at, kind, result["status"], result["message"], JOB)
    else:
        fetch.settle(connection, row_id, result["status"], result["message"])
    return result


def available(connection: sqlite3.Connection, current: str,
              source: str) -> tuple[str, str] | None:
    """(version, release page) of a newer release already found, else None.

    The stored page is checked against `source` again: an earlier version
    stored any https address.
    """
    rows = dict(connection.execute(
        "SELECT key, value FROM meta WHERE key IN (?, ?)", (LATEST_KEY, URL_KEY)))
    version, page = rows.get(LATEST_KEY), rows.get(URL_KEY)
    if (version and page and is_newer(version, current)
            and is_release_page(source, page)):
        return version, page
    return None


def is_due(connection: sqlite3.Connection, now: datetime) -> bool:
    return fetch.is_due(connection, now, JOB)


def last(connection: sqlite3.Connection):
    return fetch.last(connection, JOB)
