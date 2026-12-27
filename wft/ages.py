"""How long ago something was, in one place for every page.

Stored times are UTC; what is shown is on the machine's clock, and an age
counts the days of the calendar.
"""
from __future__ import annotations

import datetime

from wft.i18n import Text, msg, msgn


def local_time(value) -> datetime.datetime | None:
    """A stored time on the machine's clock. Stored times are UTC: a text
    without a zone and a `datetime` without one are read as UTC. None where
    there is no time to read."""
    if isinstance(value, str):
        try:
            value = datetime.datetime.fromisoformat(value)
        except ValueError:
            return None
    if value is None:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=datetime.timezone.utc)
    return value.astimezone()


def calendar_days(value, now=None, tz=None) -> int | None:
    """Days of the calendar from a stored time to `now`: 23:59 is yesterday two
    minutes later. On the machine's clock, or on `tz`'s. None without a time."""
    then = local_time(value)
    if then is None:
        return None
    today = local_time(now or datetime.datetime.now(datetime.timezone.utc))
    return max(0, (today.astimezone(tz).date() - then.astimezone(tz).date()).days)


def age_phrase(days: int) -> Text:
    """"today", "yesterday", "3 days ago" for `calendar_days`."""
    if days == 0:
        return msg("today")
    if days == 1:
        return msg("yesterday")
    return msgn("{n} day ago", "{n} days ago", days)
