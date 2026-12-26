"""Reading what a server sends, never more than the source can plausibly need.

`response.read()` takes whatever arrives into memory, and LZMA turns a few
kilobytes into gigabytes. Every request reads through here with a limit of its
own; going over it is an ordinary failed request of that source.
"""
from __future__ import annotations

import contextlib
import http.client
import lzma
import time
import urllib.parse

from wft import logfile
from wft.i18n import msg

_CHUNK = 1 << 20
#: What the LZMA decompressor may allocate, whatever a header asks for.
_LZMA_MEMORY = 256 << 20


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


@contextlib.contextmanager
def recorded(url: str, what: str):
    """One line in the log for the request made inside.

    Only the host is named: an address can carry the account id."""
    host = urllib.parse.urlsplit(str(url)).hostname or "?"
    request = _Request()
    began = time.monotonic()
    try:
        yield request
    except Exception as exc:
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
