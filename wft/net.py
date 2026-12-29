"""Reading what a server sends, never more than the source can plausibly need.

`response.read()` takes whatever arrives into memory, and LZMA turns a few
kilobytes into gigabytes. Every request reads through here with a limit of its
own; going over it is an ordinary failed request of that source.
"""
from __future__ import annotations

import contextlib
import http.client
import lzma
import socket
import time
import urllib.error
import urllib.parse

from wft import logfile
from wft.i18n import N_, error_text, fill, msg

_CHUNK = 1 << 20
#: What the LZMA decompressor may allocate, whatever a header asks for.
_LZMA_MEMORY = 256 << 20


#: What the interface says about a request that found no server, and about a
#: fault of the tracker's own. The raw error goes to the log.
NO_CONNECTION = N_("could not reach {host}; check your internet connection")
NO_SERVER = N_("could not reach the server; check your internet connection")
UNEXPECTED = N_("something went wrong inside the tracker; the log file says more")


def reason(exc: BaseException, host: str = ""):
    """What the interface says about a failed request or task: a sentence,
    never the name of an exception or the text of the library underneath."""
    host = host or getattr(exc, "wft_host", "")
    if isinstance(exc, urllib.error.HTTPError):
        return msg("{host} answered {code}", host=host or "the server",
                   code=exc.code)
    if isinstance(exc, (urllib.error.URLError, http.client.HTTPException,
                        ConnectionError, TimeoutError, socket.gaierror)):
        return fill(NO_CONNECTION, host=host) if host else NO_SERVER
    if isinstance(exc, (ArithmeticError, AssertionError, AttributeError,
                        LookupError, NameError, TypeError)):
        return UNEXPECTED
    if isinstance(exc, OSError) and exc.strerror:
        return (f"{exc.strerror}: {exc.filename}" if exc.filename
                else exc.strerror)
    return error_text(exc) or UNEXPECTED


class ResponseTooLarge(OSError):
    """More than the limit. An `OSError`, so every fetch already handles it."""


def _too_large(limit: int) -> ResponseTooLarge:
    return ResponseTooLarge(msg("the answer is larger than {limit} bytes",
                                limit=limit))


def read_capped(response, limit: int) -> bytes:
    """The body of `response`, or `ResponseTooLarge` past `limit` bytes."""
    chunks: list[bytes] = []
    total = 0
    while total <= limit:
        try:
            chunk = response.read(min(_CHUNK, limit + 1 - total))
        except TypeError:  # a response object whose read takes no size
            chunks, total = [response.read()], 0
            total = len(chunks[0])
            break
        if not chunk:
            break
        chunks.append(chunk)
        total += len(chunk)
    if total > limit:
        raise _too_large(limit)
    body = b"".join(chunks)
    # A sized read reports a cut connection as the end; `read()` raised.
    missing = getattr(response, "length", None)
    if isinstance(missing, int) and missing > 0:
        raise http.client.IncompleteRead(body, missing)
    return body


#: Seconds in which a request like the last one is only counted. The Fissures
#: page asks every two minutes for as long as it is open.
_WINDOWS = {"fissure board": 3600.0}


class _Request:
    status = None
    size = None

    def got(self, response, body: bytes) -> None:
        self.status = getattr(response, "status", None)
        self.size = len(body)


class NotAsked(ConnectionError):
    """A request that was not sent, because this run asks no service."""


#: Why this run asks no service, or empty. Set by a run that must not reach for
#: the network whatever its pages do when they are opened.
_asks_nobody = ""


def ask_nobody(why: str) -> None:
    """From here on every request of this run fails before it is sent.

    For `wf-gui --self-test`: it opens every page once, Fissures and Rivens ask
    their service on the first visit, and a self-test whose result depends on
    how fast a server answers is no test of the program. Every request goes
    through `recorded`, so that is where it stops; the caller sees a connection
    that could not be made, which every one of them already handles.
    """
    global _asks_nobody
    _asks_nobody = why


def asks_nobody() -> bool:
    """Whether this run asks no service (`ask_nobody`), for what would ask by
    itself and need not try."""
    return bool(_asks_nobody)


@contextlib.contextmanager
def recorded(url: str, what: str):
    """One line in the log for the request made inside.

    Only the host is named: an address can carry the account id."""
    host = urllib.parse.urlsplit(str(url)).hostname or "?"
    if _asks_nobody:
        refused = NotAsked(_asks_nobody)
        refused.wft_host = host
        logfile.limited(f"fetch: {what} {host}: not asked, {_asks_nobody}",
                        key=(what, host, "not asked"),
                        window=_WINDOWS.get(what, 60.0))
        raise refused
    request = _Request()
    began = time.monotonic()
    try:
        yield request
    except Exception as exc:
        # For `reason`, which is asked far from where the address is known.
        exc.wft_host = host
        code = getattr(exc, "code", None)
        reason = (f"HTTP {code}" if code is not None
                  else f"{type(exc).__name__}: {getattr(exc, 'reason', None) or exc}")
        logfile.limited(f"fetch: {what} {host}: failed after "
                        f"{time.monotonic() - began:.1f} s: {reason}",
                        key=(what, host, reason), window=_WINDOWS.get(what, 60.0))
        raise
    else:
        logfile.limited(f"fetch: {what} {host}: HTTP {request.status or 200}, "
                        f"{request.size} bytes in {time.monotonic() - began:.1f} s",
                        key=(what, host, request.status),
                        window=_WINDOWS.get(what, 60.0))


def unlzma(raw: bytes, limit: int) -> bytes:
    """An LZMA_ALONE stream, unpacked to at most `limit` bytes."""
    unpacker = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE, memlimit=_LZMA_MEMORY)
    data = unpacker.decompress(raw, max_length=limit + 1)
    if len(data) > limit:
        raise _too_large(limit)
    return data
