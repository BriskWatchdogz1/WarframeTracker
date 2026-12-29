"""The rotation through the prices of mods and arcanes, on a clock of its own.

At most one request a tick, `60 s / sources.market_rotation_per_minute` apart:
the price `wft.market.upgrades.next_due` names, or once in a while the market's
item list. Two programs on one database take turns
(`upgrades.claim_turn`). The general scheduler (`ui.scheduler`) looks every ten minutes and
is not made for that. Settings are read from the shared configuration on every
tick, so a change is in force without a restart. The request runs on a
`TaskWorker` thread with a database connection of its own, and goes through the
throttle and the pause of `wft.market.client` like every other one.

One per configuration (`shared`), so the running application and the card in
Settings speak of the same object.
"""
from __future__ import annotations

import datetime
from typing import NamedTuple

from PySide6.QtCore import QObject, QTimer, Signal

from ui.widgets import market_lookup
from ui.workers.task import TaskWorker
from wft import logfile, net
from wft.ages import local_time
from wft.data import db as dbq
from wft.market import client, upgrades

#: Seconds nothing is asked after a request that got no answer, or failed
#: inside the tracker. A protection, not a preference: without a connection, or
#: with a database that takes no write, the same request would go out at every
#: tick.
OFFLINE_WAIT_SECONDS = 15 * 60

#: The longest interval a QTimer takes, in milliseconds.
_MOST_MS = 2**31 - 1


class RotationStatus(NamedTuple):
    enabled: bool
    paused: bool                 # the market refused a request not long ago
    due: int                     # listed things with no price or an old one
    total: int                   # listed things
    last_name: str | None        # of the price asked for last
    last_at: datetime.datetime | None
    fetching: bool               # a request of the rotation is open
    offline_until: datetime.datetime | None
    held_back: bool              # a page's price button is running
    ready: bool                  # there is something a tick would ask for


class PriceRotation(QObject):
    #: The unique name of the thing whose price was just stored.
    fetched = Signal(str)
    #: The status is worth drawing again.
    changed = Signal()

    def __init__(self, cfg, clock=client.clock, parent=None):
        super().__init__(parent)
        self.cfg = cfg
        #: Seconds, for the wait after a request without an answer.
        self.clock = clock
        self._worker: TaskWorker | None = None
        self._asking = ""
        self._hold_until: float | None = None
        self._stopped = False
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)

    @property
    def busy(self) -> bool:
        return self._worker is not None

    def interval_ms(self) -> int:
        return min(_MOST_MS, round(60_000 / upgrades.per_minute(self.cfg)))

    def start(self) -> None:
        self._stopped = False
        self.timer.start(self.interval_ms())

    def stop(self) -> None:
        self._stopped = True
        self.timer.stop()

    def settings_changed(self) -> None:
        """Take over a new pace at once, not after the old interval."""
        self._apply_interval()
        self.changed.emit()

    def _apply_interval(self) -> None:
        # `setInterval` starts a running timer anew, so only on a change.
        wanted = self.interval_ms()
        if self.timer.interval() != wanted:
            self.timer.setInterval(wanted)

    def _held(self) -> float:
        """Seconds left of the wait after a request without an answer."""
        if self._hold_until is None:
            return 0.0
        return max(0.0, self._hold_until - self.clock())

    def tick(self) -> bool:
        """Ask for one thing, or nothing; False when nothing was asked."""
        self._apply_interval()
        asked = False
        if not (self._stopped or self.busy or self._held()
                or net.asks_nobody() or market_lookup.running()
                or not upgrades.enabled(self.cfg)):
            try:
                asked = self._ask_next()
            except Exception:  # noqa: BLE001 - a broken database must not fetch
                logfile.exception("prices: the rotation could not look up "
                                  "what is due")
        self.changed.emit()
        return asked

    def _ask_next(self) -> bool:
        # Never creates a database: there is none before the game data, and
        # none after "Delete everything".
        if not self.cfg.db_path.exists():
            return False
        hours = upgrades.rotation_pause_hours(self.cfg)
        connection = dbq.connect(self.cfg.db_path)
        try:
            if client.paused(connection, hours):
                return False
            if upgrades.list_wanted(connection,
                                    upgrades.rotation_list_hours(self.cfg)):
                unique = ""
            else:
                due = upgrades.next_due(
                    connection, upgrades.hold_days(self.cfg), hours)
                if due is None:
                    return False
                unique = due.unique_name
            if not upgrades.claim_turn(connection, self.interval_ms() / 1000):
                return False
            if not unique:
                upgrades.note_list_tried(connection)
        finally:
            connection.close()
        self._asking = unique
        worker = TaskWorker(self._run, unique, parent=self)
        worker.finished_ok.connect(self._done)
        worker.failed.connect(self._broke)
        self._worker = worker
        worker.start()
        return True

    def _run(self, unique: str) -> str:
        """On the worker thread: the item list for "", else one thing's price.
        What came of it: "price", "nothing", "offline" or "broke"."""
        try:
            connection = dbq.connect(self.cfg.db_path)
            try:
                if not unique:
                    client.refresh_catalogue(connection)
                    return "nothing"
                return ("price" if upgrades.fetch(connection, unique)
                        else "nothing")
            finally:
                connection.close()
        except client.MarketUnreachable:
            return "offline"
        except client.MarketError:
            # A refusal is remembered by the client, a failed price by `fetch`.
            return "nothing"
        except Exception:  # noqa: BLE001 - said in the log, asked again later
            logfile.exception("prices: a request of the rotation failed")
            return "broke"

    def _done(self, outcome: str) -> None:
        self._release()
        if outcome in ("offline", "broke"):
            self._hold_until = self.clock() + OFFLINE_WAIT_SECONDS
        elif outcome == "price":
            self.fetched.emit(self._asking)
        self.changed.emit()

    def _broke(self, _message) -> None:
        self._done("broke")

    def _release(self) -> None:
        worker, self._worker = self._worker, None
        if worker is not None:
            worker.wait()
            worker.deleteLater()

    def wait(self) -> None:
        """Let an open request end; called as the application quits."""
        if self._worker is not None:
            self._worker.wait()

    def status(self) -> RotationStatus:
        held = self._held()
        until = (datetime.datetime.now().astimezone()
                 + datetime.timedelta(seconds=held)) if held else None
        paused, due, total, name, at, ready = False, 0, 0, None, None, False
        try:
            if self.cfg.db_path.exists():
                hours = upgrades.rotation_pause_hours(self.cfg)
                days = upgrades.hold_days(self.cfg)
                connection = dbq.connect(self.cfg.db_path)
                try:
                    paused = client.paused(connection, hours)
                    due = upgrades.due_count(connection, days)
                    total = upgrades.listed_count(connection)
                    newest = upgrades.newest_fetched(connection)
                    if newest is not None:
                        name, at = newest["name"], local_time(newest["fetched_at"])
                    ready = (upgrades.next_due(connection, days, hours) is not None
                             or upgrades.list_wanted(
                                 connection,
                                 upgrades.rotation_list_hours(self.cfg)))
                finally:
                    connection.close()
        except Exception:  # noqa: BLE001 - a status line must not break a page
            logfile.limited("prices: the status of the rotation cannot be read")
        return RotationStatus(upgrades.enabled(self.cfg), paused, due, total,
                              name, at, self.busy, until,
                              market_lookup.running(), ready)


def shared(cfg) -> PriceRotation:
    """The one rotation of this configuration."""
    found = getattr(cfg, "_price_rotation", None)
    if found is None:
        found = PriceRotation(cfg)
        cfg._price_rotation = found
    return found
