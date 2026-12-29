"""The price lookup that the Ducats page and the Trading pages share.

The two buttons and their counts, the Stop button and the note beside them. The
throttle of two requests a second is not here but in `wft.market.client`, where
it holds for every thread, so the buttons and the reward screen's lookup share
it.
A page uses this by inheriting `MarketLookup` and providing `conn`, `cfg`,
`refresh()` and the two attributes set in `init_market_lookup`. A page that asks
for something else than parts (the trading pages of mods and arcanes) builds its
own button and runs its requests through `_run_lookup`.
"""
from __future__ import annotations

import contextlib
from functools import partial
from typing import NamedTuple

from PySide6.QtCore import Qt, QRect, QTimer
from PySide6.QtWidgets import QLabel, QPushButton, QSizePolicy, QWidget

from ui import theme
from ui.widgets.filter_chips import Flow
from wft import logfile, net
from wft.i18n import error_text, join, msg, shown, t, tn


#: How many button lookups of any page are running. They run in the interface
#: thread and let events through, so what asks by itself looks here first.
_running = 0


@contextlib.contextmanager
def lookup_running():
    global _running
    _running += 1
    try:
        yield
    finally:
        _running -= 1


def running() -> bool:
    """Whether a page's price button is asking the market right now."""
    return _running > 0


class _LookupFlow(Flow):
    """The buttons, one below the other where the width is short, and the note
    (the last item): beside them while it is no taller than they are there, else
    in a line of its own. In a plain row the second button pushed the page
    sideways in a narrow window at a big font."""

    def _lay_out(self, rect: QRect, place: bool) -> int:
        if len(self._items) < 2:
            return super()._lay_out(rect, place)
        *buttons, note = self._items
        field = self._field(rect)
        x, y, line = self._flow(buttons, field, place)
        rest = field.right() + 1 - x
        if (rest < note.minimumSize().width()
                or note.heightForWidth(rest) > line):
            x, y, rest = field.x(), y + line + self.spacing(), field.width()
            line = note.heightForWidth(rest)
        if place:
            note.setGeometry(QRect(x, y, rest, line))
        return y + line - rect.y() + self.contentsMargins().bottom()


class MarketRow(NamedTuple):
    """What `_market_row` puts into one section."""
    button: QPushButton      # "Look up platinum prices (n)"
    note: QLabel
    again: QPushButton       # "Refresh all prices (n)"


class MarketLookup:
    """Methods for a QWidget page that offers "Look up platinum prices (n)" and
    "Refresh all prices (n)"."""

    def init_market_lookup(self) -> None:
        #: The buttons and their note, per section. Two sections ask the
        #: market on the Ducats page, and one pair of attributes for both meant
        #: the parts button drove the sets label.
        self._market_widgets: dict[str, MarketRow] = {}
        self._stop_fetch = False

    def _price_max_age(self) -> float:
        """How long a price is current, from the page's configuration."""
        from wft.market import client as market

        return market.price_max_age(getattr(self, "cfg", None))

    def _market_age_note(self, uniques: list[str]) -> str:
        """When the prices of these rows were checked.

        Of these rows and not of the newest price stored: any other page, and
        the reward screen after every run, stores prices too, and "today" over
        prices of last week would be a wrong date.
        """
        from wft import trading
        from wft.market import client as market

        hours = self._price_max_age()
        current, older, old_version = [], 0, 0
        for slug in {market.slug_for(self.conn, u) for u in uniques} - {None}:
            price = market.stored_price(self.conn, slug)
            if price is None:
                continue
            if market.cached_price(self.conn, slug, hours) is not None:
                current.append(price["fetched_at"])
            elif market.is_from_older_version(self.conn, slug, hours):
                old_version += 1
            else:
                older += 1
        if not (current or older or old_version):
            return t("warframe.market has not been asked yet.")
        said = []
        if current:
            said.append(t("Prices from warframe.market, checked {dates}.",
                          dates=trading.date_span(current)))
        # The rest is named as well: the Trading pages show it with its age, the
        # Ducats page shows a dash for it.
        if older:
            said.append(
                tn("{n} price(s) here are older than {age}.",
                   "{n} price(s) here are older than {age}.", older,
                   age=market.hours_words(hours))
                if current or old_version else
                t("No price here is newer than {age}.",
                  age=market.hours_words(hours)))
        if old_version:
            said.append(tn(
                "{n} price(s) here were stored by an older version of the "
                "tracker; a lookup asks for them again.",
                "{n} price(s) here were stored by an older version of the "
                "tracker; a lookup asks for them again.", old_version))
        return " ".join(said)

    def _lookup_plan(self, uniques: list[str], max_age_hours: float | None = None):
        """What a lookup would do for these rows: `market.lookup_plan` with the
        configured age of the item list. A price is current for `max_age_hours`,
        by default the configured age; "Refresh all prices" passes its shorter
        one. Both buttons, their counts and tooltips, the fetch and the Trading
        pages' line about parts without a price all read it."""
        from wft.market import client as market

        return market.lookup_plan(
            self.conn, uniques, market.catalogue_max_age(getattr(self, "cfg", None)),
            self._price_max_age() if max_age_hours is None else max_age_hours)

    def _refusal(self) -> str:
        """Why "Refresh all prices" may not ask now, or "": the market refused a
        request not long ago."""
        from wft.market import client as market

        hours = market.pause_hours(getattr(self, "cfg", None))
        if not market.paused(self.conn, hours):
            return ""
        return msg("Refreshing is paused: warframe.market refused a request "
                   "less than {age} ago.",
                   age=market.hours_words(hours, dative=True))

    @staticmethod
    def _cost(plan) -> str:
        """What the pending requests of a plan take, for a tooltip."""
        count = len(plan.pending)
        return t("{count} request(s) at two a second — about {seconds} "
                 "second(s).", count=count, seconds=max(1, round(count * 0.5)))

    @staticmethod
    def _list_first(plan) -> str:
        """The tooltip's sentence about the item list, or ""."""
        if not plan.catalogue:
            return ""
        # The parts the stored item list does not know: the list is asked for
        # once first, and a part it still lacks then is not traded there and
        # costs no request.
        return " " + tn(
            "First fetches warframe.market's item list once: {n} part(s) are "
            "not in the stored one.",
            "First fetches warframe.market's item list once: {n} part(s) are "
            "not in the stored one.", len(plan.unknown))

    def _older_count(self, plan, max_age_hours: float) -> int:
        """The recent prices an older version stored, which this plan asks for
        although a recent price "is not asked again"."""
        from wft.market import client as market

        return sum(market.is_from_older_version(
                       self.conn, market.slug_for(self.conn, unique), max_age_hours)
                   for unique in plan.pending
                   if plan.states[unique] == market.ASK)

    def _market_row(self, uniques: list[str], key: str) -> QWidget:
        """The two lookup buttons and what they will cost, for one section.

        Never fetches on opening the page: prices are somebody else's server,
        and a page that asks on sight spends a request every time it is built.
        The count is on the button because the two sections are not the same
        size - a handful of sets against four dozen parts - and a button that
        does not say it is about to take half a minute is a button that gets
        pressed once.
        """
        button = self._lookup_button(uniques, key)
        again = self._refresh_button(uniques, key)
        note = QLabel(self._market_age_note(uniques))
        note.setTextFormat(Qt.PlainText)
        note.setWordWrap(True)  # 870px unwrapped: the page ran sideways at 20pt
        note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        self._market_widgets[key] = MarketRow(button, note, again)
        holder = QWidget()
        # As tall as the lines need, and no taller (as `FilterChips`).
        holder.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        row = _LookupFlow(holder)
        for widget in (button, again, note):
            row.addWidget(widget)
        return holder

    def _lookup_button(self, uniques: list[str], key: str) -> QPushButton:
        """"Look up platinum prices (n)": the prices that are not current."""
        from wft.market import client as market

        max_age = self._price_max_age()
        plan = self._lookup_plan(uniques, max_age)
        pending = plan.pending
        button = QPushButton(
            t("Platinum prices are current")
            if not pending and market.CURRENT in plan.states.values()
            else t("Look up platinum prices ({count})", count=len(pending)))
        button.setEnabled(bool(pending))
        if pending:
            older = self._older_count(plan, max_age)
            age = market.hours_words(max_age, dative=True)
            said = (t("{cost} Prices fetched in the last {age} are not asked "
                      "again, except {count} that an older version of the "
                      "tracker stored.",
                      cost=self._cost(plan), age=age, count=older)
                    if older else
                    t("{cost} Prices fetched in the last {age} are not asked "
                      "again.", cost=self._cost(plan), age=age))
            button.setToolTip(said + self._list_first(plan))
        button.clicked.connect(
            lambda: self._fetch_prices(pending, key, max_age))
        return button

    def _refresh_button(self, uniques: list[str], key: str) -> QPushButton:
        """"Refresh all prices (n)": the current prices as well, unless they
        were checked a moment ago. The same lookup with a shorter age."""
        from wft.market import client as market

        min_age = market.refresh_min_age(getattr(self, "cfg", None))
        plan = self._lookup_plan(uniques, min_age)
        pending, refusal = plan.pending, self._refusal()
        button = QPushButton(t("Refresh all prices ({count})",
                               count=len(pending)))
        button.setEnabled(bool(pending) and not refusal)
        if refusal:
            tip = shown(refusal)
        elif pending:
            older = self._older_count(plan, min_age)
            values = dict(cost=self._cost(plan),
                          age=market.hours_words(self._price_max_age()),
                          recent=market.hours_words(min_age, dative=True))
            tip = (t("{cost} Asks again although a price counts as current for "
                     "{age}; one checked less than {recent} ago is left alone, "
                     "except {count} that an older version of the tracker "
                     "stored.", count=older, **values)
                   if older else
                   t("{cost} Asks again although a price counts as current for "
                     "{age}; one checked less than {recent} ago is left alone.",
                     **values)) + self._list_first(plan)
        elif market.CURRENT in plan.states.values():
            tip = t("Every price here was checked less than {age} ago.",
                    age=market.hours_words(min_age, dative=True))
        else:
            tip = t("Nothing here is traded on warframe.market.")
        button.setToolTip(tip)
        button.clicked.connect(
            lambda: self._fetch_prices(pending, key, min_age, again=True))
        return button

    def _fetch_prices(self, uniques: list[str], key: str, max_age_hours: float,
                      again: bool = False) -> None:
        """Ask the market for these rows, one at a time, and stop when told.

        A price younger than `max_age_hours` is not asked for. `again` is
        "Refresh all prices", see `_run_lookup`.

        Synchronous on purpose: one request after the other is all the rate
        allows, so threads would gain nothing here. The interval itself is
        kept by the client, for these buttons and the reward screen's lookup
        together, whichever thread asks. An earlier attempt to measure a
        rate limit on a Warframe service locked a player out of the game, so
        both stay slow.

        What the parts list adds is length. Four dozen requests at two a
        second is half a minute, which is too long to be unstoppable - so the
        button becomes the way out, and the rows fetched before it was pressed
        are kept. `processEvents` is already in the loop for the progress
        line; the stop flag rides along with it.
        """
        self._run_lookup(key, again, lambda note, may_ask: self._ask_each(
            uniques, max_age_hours, note, may_ask))

    def _run_lookup(self, key: str, again: bool, ask) -> None:
        """One press of a button of section `key`: `ask(note, may_ask)` sends
        its requests, saying its progress in `note` and asking `may_ask()`
        right before each one.

        The button becomes Stop. With `again` the pause after a refusal holds
        for it, also when that came after the page was built. A refusal that
        comes while this runs ends the run, whoever got it: the reward screen
        asks from a thread of its own, and another page can run its own lookup
        inside this one.
        """
        from PySide6.QtWidgets import QApplication
        from wft.market import client as market

        refused_before = market.last_refusal()

        def may_ask() -> bool:
            """Whether the next request may go: asked right before each one,
            with every click taken in that came during the wait for its turn."""
            QApplication.processEvents()         # paints the progress line
            market.wait_for_turn()
            QApplication.processEvents()
            if self._stop_fetch:
                return False
            refusal = self._refusal() if again else ""
            if not refusal and market.last_refusal() != refused_before:
                refusal = msg("Stopped: warframe.market refused a request in "
                              "the meantime.")
            if refusal:
                raise market.MarketRefused(refusal)
            return True

        row = self._market_widgets[key]
        button, note = (row.again if again else row.button), row.note
        self._stop_fetch = False
        # One lookup at a time: a second one started from inside this loop
        # would rebuild the page under it.
        for other in self._market_widgets.values():
            for widget in (other.button, other.again):
                widget.setEnabled(widget is button)
        # As wide as before: a narrower button would move to another line of the
        # row, away from the pointer that may want to stop it.
        button.setMinimumWidth(button.sizeHint().width())
        button.setText(t("Stop"))
        button.clicked.disconnect()
        button.clicked.connect(self.stop_fetching)
        with lookup_running():
            failure = self._failure_of(lambda: ask(note, may_ask))
        # Whatever was fetched before a failure is already stored, so the page
        # is rebuilt either way and the message survives it.
        self.refresh()
        if failure:
            self._market_widgets[key].note.setText(shown(failure))
        if failure or self._stop_fetch:
            self._hold_buttons()

    def _ask_each(self, uniques: list[str], max_age_hours: float,
                  note: QLabel, may_ask) -> None:
        """The requests of one run of `_fetch_prices`."""
        from wft.market import client as market

        # At most one item list per click: after it the list is recent, so the
        # second plan asks for prices only. A part still missing from it is not
        # traded there and is left out of the requests.
        if self._lookup_plan(uniques, max_age_hours).catalogue:
            note.setText(t("Fetching the market's item list…"))
            if may_ask():
                market.refresh_catalogue(self.conn)
                uniques = self._lookup_plan(uniques, max_age_hours).pending
        for done, unique in enumerate(uniques, start=1):
            note.setText(t("Asking warframe.market… {done} of {total}",
                           done=done, total=len(uniques)))
            if not may_ask():
                break
            market.price_for(self.conn, unique, fetch=True,
                             max_age_hours=max_age_hours)

    def _failure_of(self, run) -> str:
        """Run the requests of one press; what went wrong, or ""."""
        from wft.market import client as market

        failure = ""
        try:
            run()
        except market.MarketError as exc:
            failure = error_text(exc)
            if isinstance(exc, market.MarketRefused) and exc.code is not None:
                hours = market.pause_hours(getattr(self, "cfg", None))
                failure = join(" ", [failure, msg("No refresh for {age}.",
                                                  age=market.hours_words(hours))])
        except Exception as exc:  # noqa: BLE001 - the buttons must come back
            import traceback

            traceback.print_exc()
            logfile.exception("prices: the lookup failed")
            failure = t("The lookup failed: {error}", error=net.reason(exc))
        return failure

    def _hold_buttons(self) -> None:
        """Keep the new buttons off for as long as a double click lasts.

        After a run that ended early they still have rows to ask for, and one
        stands where Stop was. A second, impatient click on Stop that is still
        on its way would press it and start the next run.
        """
        from PySide6.QtWidgets import QApplication

        for row in self._market_widgets.values():
            for button in (row.button, row.again):
                if button.isEnabled():
                    button.setEnabled(False)
                    # A child of the button, so it goes when the page is rebuilt.
                    timer = QTimer(button)
                    timer.setSingleShot(True)
                    timer.timeout.connect(partial(button.setEnabled, True))
                    timer.start(QApplication.doubleClickInterval())

    def stop_fetching(self) -> None:
        """Leave the rest of the queue unasked. Nothing already stored is lost.
        The Stop button, and `MainWindow` when it is closed."""
        self._stop_fetch = True
