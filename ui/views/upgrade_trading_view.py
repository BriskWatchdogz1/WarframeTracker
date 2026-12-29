"""The Mods and Arcanes pages under Trading: what can be given away, what is
still missing, both prices, and the message for other players.

One class for both kinds, with a switch between the two lists. The rows are
`wft.upgrades.lists.offer_rows` and `want_rows`, the words of their cells
`ui.widgets.upgrade_cells`, the message `lists.message` of the rows the table
shows. "It's gone" writes through `wft.upgrades.holdings.give_away`, never
more than the row's `spare` names. The price button runs through
`MarketLookup`, so it has the same Stop and pause as the other price buttons
and the rotation waits while it asks.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QFrame, QLabel, QMenu, QPushButton,
    QScrollArea, QSizePolicy, QTableWidgetItem, QToolButton, QVBoxLayout,
    QWidget,
)

from ui import file_dialogs, theme
from ui.views.ducat_view import GONE, GONE_HEADER
from ui.views.trading_view import COPIED_MS
from ui.widgets import upgrade_cells as cells
from ui.widgets.booked_line import BookedLine
from ui.widgets.empty_state import NO_DATA, no_game_data
from ui.widgets.filter_chips import FlowRow
from ui.widgets.market_lookup import MarketLookup, MarketRow
from ui.widgets.messages import ask
from ui.widgets.stack_row import StackRow
from ui.widgets.tables import (
    Sort, action_cell, keep_rows, narrow, order_by, simple_table, sortable,
)
from ui.workers import price_rotation
from wft import trading
from wft.data import db as dbq
from wft.i18n import shown, t, tn
from wft.market import client, upgrades as market
from wft.upgrades import holdings, lists, worth

#: The rows the table keeps in a window too low for the whole page.
LEAST_ROWS = 6
#: The least width of the name column in ems of the text.
NAME_EM = 8

OFFER, WANT = "offer", "want"


def _today() -> dt.date:
    return dt.date.today()


def _label(text: str = "", colour: str | None = None,
           weight: int | None = None) -> QLabel:
    label = QLabel(text)
    label.setWordWrap(True)
    label.setTextFormat(Qt.PlainText)
    if colour:
        label.setStyleSheet(theme.text("body", colour, weight))
    return label


def _say(label: QLabel, text: str) -> None:
    """A line that is only there while it has something to say."""
    label.setText(text)
    label.setVisible(bool(text))


class _Note(QLabel):
    """The words beside the price button: no line of their own without any."""

    def setText(self, text: str) -> None:  # noqa: N802 - Qt override
        super().setText(text)
        self.setHidden(not text)


class UpgradeTradingView(MarketLookup, QWidget):
    #: Something was written to the inventory: the window's status line.
    holdings_changed = Signal()

    def __init__(self, cfg, kind: str, parent=None):
        super().__init__(parent)
        if kind not in ("mod", "arcane"):
            raise ValueError(f"kind is 'mod' or 'arcane', not {kind!r}")
        self.cfg = cfg
        self.kind = kind
        self.side = OFFER
        self.conn = dbq.connect(cfg.db_path)
        # A file that is no database opens without a word and fails at the
        # first read. Read here, so that the window puts its placeholder there.
        self.conn.execute("SELECT 1 FROM upgrades LIMIT 1").fetchone()
        self.init_market_lookup()
        #: The rows of the side shown, cheap ones included, and those the
        #: table shows, in its order.
        self.rows: list[lists.Row] = []
        self.shown_rows: list[lists.Row] = []
        #: How many copies the table leaves out as cheap, or would.
        self.cheap = 0
        self.show_cheap = False
        self.table = None
        self._order = {side: {"column": 0, "descending": False}
                       for side in (OFFER, WANT)}
        #: Whether the table is too narrow for the long cells.
        self._compact = False
        #: Whether this page's price button is asking right now.
        self._asking = False
        #: (unique name, rank, number held) that the booked line speaks of.
        self._booked_of: tuple[str, int, int] | None = None
        self._build_ui()
        price_rotation.shared(cfg).fetched.connect(self._price_fetched)

    # -- the page ----------------------------------------------------------
    def _build_ui(self) -> None:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(*theme.page_margins())
        layout.setSpacing(theme.px(0.55))

        title = QLabel(t("Mods") if self.kind == "mod" else t("Arcanes"))
        title.setObjectName("ViewTitle")
        layout.addWidget(title)
        self.subtitle = QLabel()
        self.subtitle.setObjectName("ViewSubtitle")
        self.subtitle.setWordWrap(True)
        layout.addWidget(self.subtitle)

        sides = FlowRow(spacing=theme.px(0.4))
        group = QButtonGroup(self)
        self.side_buttons = {}
        for side, text in ((OFFER, t("I offer")), (WANT, t("I want"))):
            button = QToolButton()
            button.setObjectName("FilterChip")
            button.setText(text)
            button.setCheckable(True)
            button.setChecked(side == self.side)
            button.clicked.connect(
                lambda _checked, side=side: self.choose_side(side))
            group.addButton(button)
            sides.add(button)
            self.side_buttons[side] = button
        layout.addWidget(sides)

        self.age_label = _label(colour=theme.TEXT_DIM)
        self.old_label = _label(colour=theme.WARN, weight=600)
        self.shipped_label = _label(colour=theme.WARN)
        for label in (self.age_label, self.old_label, self.shipped_label):
            layout.addWidget(label)
        self.price_holder = QVBoxLayout()
        self.price_holder.setContentsMargins(0, 0, 0, 0)
        layout.addLayout(self.price_holder)

        self.empty_label = _label(colour=theme.TEXT_DIM)
        layout.addWidget(self.empty_label)
        self.table_stack = QVBoxLayout()
        layout.addLayout(self.table_stack, 1)

        # Under the table: coming and going, it moves no row.
        self.booked = BookedLine()
        layout.addWidget(self.booked)
        self.total_label = _label()
        layout.addWidget(self.total_label)
        self.cheap_label = _label(colour=theme.TEXT_DIM)
        self.cheap_button = QPushButton()
        self.cheap_button.clicked.connect(self._toggle_cheap)
        self.cheap_row = StackRow(spacing=theme.px(0.6))
        self.cheap_row.addWidget(self.cheap_label, 1, least=theme.px(14))
        self.cheap_row.addWidget(self.cheap_button)
        layout.addWidget(self.cheap_row)

        buttons = FlowRow(spacing=theme.px(0.4))
        self.copy_button = QPushButton(t("Copy message"))
        self.copy_button.setObjectName("Primary")
        self.copy_button.setToolTip(t("The message is written in English, "
                                      "because other players read it."))
        self.copy_button.clicked.connect(self._copy)
        self.save_button = QPushButton(t("Save as a text file..."))
        self.save_button.clicked.connect(self._save)
        buttons.add(self.copy_button)
        buttons.add(self.save_button)
        layout.addWidget(buttons)
        self.copied_note = _label(colour=theme.GOOD, weight=600)
        layout.addWidget(self.copied_note)
        # Takes the room where there is no table: the rest stays at the top.
        layout.addStretch()

        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.NoFrame)
        area.setFocusPolicy(Qt.NoFocus)
        area.setWidget(page)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(area)

    def _subtitle(self) -> str:
        if self.side == OFFER:
            return (t("Copies you can give away: of each mod, everything but "
                      "one at its highest rank.") if self.kind == "mod" else
                    t("Arcanes you can give away: what goes beyond a full "
                      "stack of the highest rank."))
        return (t("Mods you do not have and warframe.market trades.")
                if self.kind == "mod" else
                t("Arcanes below a full stack of the highest rank, and how "
                  "many unranked copies are still needed."))

    def choose_side(self, side: str) -> None:
        self.side = side
        self.side_buttons[side].setChecked(True)
        self.show_cheap = False
        self._booked_of = None
        self.booked.hide()
        self._drop_table()
        self.refresh()

    # -- reading -----------------------------------------------------------
    def refresh(self) -> None:
        read = lists.offer_rows if self.side == OFFER else lists.want_rows
        self.rows = read(self.conn, self.kind, self.cfg)
        self._drop_stale_booking()
        self._show()

    def _drop_stale_booking(self) -> None:
        """Hide the booked line where its number no longer holds: another
        page or a file has changed it since."""
        if self._booked_of is None:
            return
        unique_name, rank, count = self._booked_of
        if holdings.held(self.conn, unique_name).get(rank, 0) != count:
            self._booked_of = None
            self.booked.hide()

    def _listed_rows(self) -> list[lists.Row]:
        """The rows the table shows, in no order yet; sets `cheap`."""
        if self.side != OFFER:
            self.cheap = 0
            return list(self.rows)
        kept, self.cheap = lists.split_cheap(self.rows, self.cfg)
        return list(self.rows) if self.show_cheap else kept

    def _show(self) -> None:
        self.subtitle.setText(self._subtitle())
        self.shown_rows = self._listed_rows()
        self._fill()
        self._show_lines()

    def _why_empty(self) -> str:
        """Why the table has no row, or ""."""
        if self.shown_rows:
            return ""
        mods = self.kind == "mod"
        if no_game_data(self.conn) or self.conn.execute(
                "SELECT 1 FROM upgrades WHERE kind = ? LIMIT 1",
                (self.kind,)).fetchone() is None:
            return str(shown(NO_DATA))
        if self._list_missing():
            return t("warframe.market’s list of mods and arcanes is not here "
                     "yet. It comes by itself while the tracker is open, or "
                     "press the button above.")
        if self.side == WANT:
            return (t("No mod is missing.") if mods
                    else t("Every arcane is at a full stack."))
        if not holdings.all_held(self.conn, self.kind):
            page = t("Mods") if mods else t("Arcanes")
            return t("Nothing is recorded yet. Enter what you hold on the "
                     "{page} page under Collection, or read a file in with the "
                     "command “wf upgrades import FILE”.", page=page)
        if self.rows:
            return t("Everything spare is under {price}p.",
                     price=worth.min_platinum(self.cfg))
        return (t("No spare mod: of what warframe.market trades, you hold no "
                  "copy you could give away.") if mods else
                t("No spare arcane: nothing goes beyond a full stack."))

    def _list_missing(self) -> bool:
        return self.conn.execute(
            "SELECT 1 FROM market_upgrades WHERE kind = ? LIMIT 1",
            (self.kind,)).fetchone() is None

    # -- the lines around the table ----------------------------------------
    def _priced_rows(self) -> list[lists.Row]:
        """The shown rows that show a price."""
        return [row for row in self.shown_rows
                if any(cells.price_quote(row, at_max, self.cfg).platinum
                       is not None for at_max in (False, True))]

    def _show_lines(self) -> None:
        _say(self.empty_label, self._why_empty())
        priced = self._priced_rows()
        days = market.hold_days(self.cfg)
        stamps = [row.price["fetched_at"] for row in priced]
        if priced:
            said = t("Prices from warframe.market, checked {dates}.",
                     dates=trading.date_span(stamps))
        elif self.shown_rows:
            said = (t("No price for these rows yet. Prices come by themselves "
                      "while the tracker is open, or press the button below.")
                    if market.enabled(self.cfg) else
                    t("No price for these rows yet. Press the button below to "
                      "ask for them."))
        else:
            said = ""
        _say(self.age_label, said)
        old = [row.price["fetched_at"] for row in priced
               if market.is_old(row.price, days)]
        _say(self.old_label, tn(
            "Old prices: {n} row here was checked more than {age} ago, the "
            "oldest on {date}. Do not take it for today’s price.",
            "Old prices: {n} rows here were checked more than {age} ago, the "
            "oldest on {date}. Do not take them for today’s prices.",
            len(old), age=client.hours_words(days * 24, dative=True),
            date=trading.date_span([min(old)])) if old else "")
        shipped = [row.price["fetched_at"] for row in priced
                   if row.price["origin"] == "shipped"]
        _say(self.shipped_label, tn(
            "{n} row here shows a price that came with the program, checked "
            "{dates}.",
            "{n} rows here show a price that came with the program, checked "
            "{dates}.", len(shipped),
            dates=trading.date_span(shipped)) if shipped else "")

        offer = self.side == OFFER
        _say(self.total_label, t(
            "Together: {platinum}p. Rows with too few offers are not counted.",
            platinum=lists.total(self.shown_rows))
            if offer and self.shown_rows else "")
        price = worth.min_platinum(self.cfg)
        self.cheap_row.setVisible(offer and bool(self.cheap))
        if self.cheap:
            self.cheap_label.setText(
                tn("{n} copy under {price}p is listed as well.",
                   "{n} copies under {price}p are listed as well.",
                   self.cheap, price=price) if self.show_cheap else
                tn("{n} more copy under {price}p", "{n} more copies under "
                   "{price}p", self.cheap, price=price))
            self.cheap_button.setText(t("Hide them") if self.show_cheap
                                      else t("Show them"))
        for button in (self.copy_button, self.save_button):
            button.setEnabled(bool(self.shown_rows))
        self.copied_note.setText("")
        self.copied_note.setVisible(False)
        self._show_price_button()

    def _toggle_cheap(self) -> None:
        self.show_cheap = not self.show_cheap
        self._show()

    # -- the price button --------------------------------------------------
    def _to_ask(self) -> list[str]:
        """What one press of the price button asks for: shown rows whose price
        is missing or old, at most `market.BUTTON_MOST`. Never one checked less
        than the least age of "Refresh all prices" ago."""
        days = max(market.hold_days(self.cfg),
                   client.refresh_min_age(self.cfg) / 24)
        hours = client.pause_hours(self.cfg)
        return market.button_choice(self.shown_rows, days, hours)

    def _show_price_button(self) -> None:
        # The button of a running lookup is its Stop button: left as it is.
        if self._asking:
            return
        while self.price_holder.count():
            self.price_holder.takeAt(0).widget().deleteLater()
        self._market_widgets = {}
        listing = self._list_missing() and self.conn.execute(
            "SELECT 1 FROM upgrades WHERE kind = ? LIMIT 1",
            (self.kind,)).fetchone() is not None
        pending = self._to_ask()
        refusal = self._refusal()
        if listing:
            text = t("Fetch the market’s item list")
        elif not pending and self._priced_rows():
            text = t("Platinum prices are current")
        else:
            text = t("Look up platinum prices ({count})", count=len(pending))
        button = QPushButton(text)
        # As wide as its words, also where no note stands beside it.
        button.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Fixed)
        button.setEnabled(bool(pending or listing) and not refusal)
        if refusal:
            button.setToolTip(str(shown(refusal)))
        elif pending:
            age = client.hours_words(market.hold_days(self.cfg) * 24,
                                     dative=True)
            count = len(pending)
            button.setToolTip(t(
                "{count} request(s) at two a second — about {seconds} "
                "second(s).", count=count,
                seconds=max(1, round(count * client.MIN_INTERVAL))) + " " + t(
                "Prices fetched in the last {age} are not asked again.",
                age=age))
        note = _Note()
        note.setWordWrap(True)
        note.setTextFormat(Qt.PlainText)
        note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        button.clicked.connect(lambda: self._look_up(pending, listing))
        holder = StackRow(spacing=theme.px(0.6))
        holder.addWidget(button)
        holder.addWidget(note, 1, least=theme.px(14))
        holder.addStretch(1)
        self.price_holder.addWidget(holder)
        # Said once the note has its place: a label of its own would open.
        note.setText(str(shown(refusal)) if refusal else "")
        self._market_widgets["list"] = MarketRow(button, note, button)

    def _look_up(self, pending: list[str], listing: bool) -> None:
        def requests(note, may_ask) -> None:
            self._asking = True
            try:
                if listing:
                    note.setText(t("Fetching the market's item list…"))
                    if may_ask():
                        client.refresh_catalogue(self.conn)
                    return
                for done, unique in enumerate(pending, start=1):
                    note.setText(t("Asking warframe.market… {done} of {total}",
                                   done=done, total=len(pending)))
                    if not may_ask():
                        break
                    market.fetch(self.conn, unique)
                    self._price_fetched(unique)
            finally:
                self._asking = False

        self._run_lookup("list", True, requests)

    def _price_fetched(self, unique_name: str) -> None:
        """Write the new prices of one row. The table is filled anew only where
        the row moved across the limit of cheap ones. A page that is not shown
        reads everything again when it is opened."""
        if not self.isVisible():
            return
        index = next((i for i, row in enumerate(self.rows)
                      if row.unique_name == unique_name), None)
        if index is None:
            return
        fresh = lists.one_row(self.conn, unique_name, self.cfg)
        if fresh is None:
            return
        self.rows[index] = fresh
        now = {row.unique_name: row for row in self._listed_rows()}
        if set(now) != {row.unique_name for row in self.shown_rows}:
            self.shown_rows = list(now.values())
            self._fill()
        else:
            self.shown_rows[:] = [now[row.unique_name]
                                  for row in self.shown_rows]
            if self.table is not None and unique_name in now:
                self._write_figures(self.table, self._compact,
                                    only=unique_name)
        self._show_lines()

    # -- the table ---------------------------------------------------------
    def _spare_text(self, row) -> str:
        return ", ".join(f"{cells.rank_word(rank)} ×{count}" for rank, count
                         in sorted(row.spare.items(), reverse=True))

    def _worth_text(self, row, compact: bool) -> str:
        value = row.worth
        if value is None or value.platinum is None:
            return cells.NO_FIGURE
        if row.kind == "mod" or compact:
            return f"{value.platinum}p"
        words = lists.worth_text(value, lambda count, price: tn(
            "{n} full stack {price}p", "{n} full stacks {price}p each", count,
            price=price))
        return f"{words} = {value.platinum}p"

    def _fill_worth(self, item: QTableWidgetItem, row, compact: bool) -> None:
        item.setText(self._worth_text(row, compact))
        thin = bool(row.worth and row.worth.thin)
        said = [t("Not counted in the total: too few offers for a market "
                  "price.")] if thin else []
        if compact:
            # A narrow table has no room for the two price columns.
            said += [f"{head}: {cells.price_text(row, at_max, self.cfg)}"
                     for head, at_max in ((t("Rank 0"), False),
                                          (t("Max rank"), True))]
        item.setToolTip("\n".join(said))
        item.setData(Qt.ForegroundRole,
                     theme.qcolor(theme.TEXT_DIM) if thin else None)

    def _columns(self) -> list[tuple]:
        """(key, heading, cell text, sort)."""
        def price(at_max):
            def key(row):
                found = cells.price_quote(row, at_max, self.cfg).platinum
                return -1 if found is None else found
            return ("max" if at_max else "rank0",
                    t("Max rank") if at_max else t("Rank 0"),
                    lambda row: "", Sort(key, descending_first=True))

        name = ("name", t("Mod") if self.kind == "mod" else t("Arcane"),
                lambda row: str(shown(row.name)),
                Sort(lambda row: str(shown(row.name)).casefold()))
        if self.side == OFFER:
            spare = ("spare", t("Spare"), self._spare_text,
                     Sort(lambda row: (cells.arcane_units(row.spare, self.cfg)
                                       if row.kind == "arcane"
                                       else sum(row.spare.values())),
                          descending_first=True))
            value = ("worth", t("Worth"), lambda row: "",
                     Sort(lambda row: (-1 if row.worth is None
                                       or row.worth.platinum is None
                                       or row.worth.thin
                                       else row.worth.platinum),
                          descending_first=True))
            return [name, spare, price(False), price(True), value,
                    ("gone", str(shown(GONE_HEADER)),
                     lambda row: str(shown(GONE)), None)]
        if self.kind == "mod":
            return [name, price(False), price(True)]
        more = ("more", t("To max rank"),
                lambda row: cells.to_max_text(row, self.cfg),
                Sort(lambda row: row.missing, descending_first=True))
        return [name, more, price(False), price(True)]

    def _drop_table(self) -> None:
        if self.table is not None:
            self.table_stack.removeWidget(self.table)
            self.table.setParent(None)
            self.table.deleteLater()
            self.table = None

    def _fill(self) -> None:
        """A new table for `shown_rows`, keeping the place and the selection."""
        place, chosen = 0, None
        if self.table is not None:
            place = self.table.verticalScrollBar().value()
            current = self.table.currentRow()
            if 0 <= current < self.table.rowCount():
                chosen = self.table.item(current, 0).data(Qt.UserRole)
        self._drop_table()
        if not self.shown_rows:
            return
        columns = self._columns()
        keys = [column[0] for column in columns]
        sorts = {index: column[3] for index, column in enumerate(columns)
                 if column[3] is not None}
        order = self._order[self.side]
        table = simple_table([column[1] for column in columns],
                             len(self.shown_rows), fit=False)
        self.table = table
        self._keys = keys

        def fill():
            order_by(self.shown_rows, sorts, order,
                     tiebreak=lambda row: (row.name.casefold(),
                                           row.unique_name))
            table.setUpdatesEnabled(False)
            try:
                for index, row in enumerate(self.shown_rows):
                    for column, (key, _head, make, _sort) in enumerate(columns):
                        if key == "gone":
                            item = action_cell(make(row))
                        else:
                            item = QTableWidgetItem(make(row))
                        if key == "name":
                            item.setData(Qt.UserRole, row.unique_name)
                        table.setItem(index, column, item)
            finally:
                table.setUpdatesEnabled(True)
            self._write_figures(table, self._compact)

        fill()
        sortable(table, sorts, order, fill)
        compact = lambda short: self._write_figures(table, short)
        if self.side == OFFER:
            # What it is worth stays longer than the two prices, and goes
            # only where the button would otherwise be out of sight.
            narrow(table, shrink=(0, 1), drop=(3, 2), last=(4,),
                   floors={0: NAME_EM}, compact=compact)
        else:
            narrow(table, shrink=(0,),
                   last=(1,) if self.kind == "arcane" else (),
                   floors={0: NAME_EM}, compact=compact)
        keep_rows(table, LEAST_ROWS)
        table.cellClicked.connect(self._clicked)
        self.table_stack.addWidget(table, 1)
        for index, row in enumerate(self.shown_rows):
            if row.unique_name == chosen:
                table.selectRow(index)
                break
        if place:
            table.doItemsLayout()
            table.verticalScrollBar().setValue(place)

    def _write_figures(self, table, compact: bool,
                       only: str | None = None) -> None:
        """Write the price and worth cells, long or short, of every row or of
        one."""
        self._compact = compact
        by_name = {row.unique_name: row for row in self.shown_rows}
        for index in range(table.rowCount()):
            named = table.item(index, 0)
            if named is None:
                continue
            row = by_name.get(named.data(Qt.UserRole))
            if row is None or (only and row.unique_name != only):
                continue
            for column, key in enumerate(self._keys):
                item = table.item(index, column)
                if key in ("rank0", "max"):
                    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                    cells.fill_price(item, row, key == "max", self.cfg,
                                     compact)
                elif key == "worth":
                    self._fill_worth(item, row, compact)

    def _row_at(self, index: int) -> lists.Row | None:
        if self.table is None or not 0 <= index < self.table.rowCount():
            return None
        unique = self.table.item(index, 0).data(Qt.UserRole)
        return next((row for row in self.shown_rows
                     if row.unique_name == unique), None)

    # -- "It's gone" -------------------------------------------------------
    def _clicked(self, index: int, column: int) -> None:
        if self.side == OFFER and column == len(self._keys) - 1:
            row = self._row_at(index)
            if row is not None:
                # From the event loop, not from the table's own event: a price
                # that arrives under the menu or the question may replace the
                # table, which Qt would then delete while still inside it.
                unique = row.unique_name
                QTimer.singleShot(0, self, lambda: self._gone_of(unique))

    def _gone_of(self, unique_name: str) -> None:
        """`_gone` for the thing clicked, where the table still has it."""
        if self.side != OFFER or self.table is None:
            return
        row = next((row for row in self.shown_rows
                    if row.unique_name == unique_name), None)
        if row is not None:
            self._gone(row)

    def _choose_rank(self, row) -> int | None:
        """The rank of the card that went: the only one with a spare, else
        the one picked from a menu; None where none was picked."""
        ranks = sorted(row.spare, reverse=True)
        if len(ranks) == 1:
            return ranks[0]
        menu = QMenu(self)
        menu.addAction(t("Which card is gone?")).setEnabled(False)
        for rank in ranks:
            menu.addAction(
                f"{cells.rank_word(rank)} ×{row.spare[rank]}").setData(rank)
        picked = self._pick(menu)
        menu.deleteLater()
        return None if picked is None else picked.data()

    def _pick(self, menu: QMenu):
        """The action chosen from the menu under the pointer, or None."""
        return menu.exec(QCursor.pos())

    def _gone(self, row) -> None:
        rank = self._choose_rank(row)
        if rank is None:
            return
        held = holdings.held(self.conn, row.unique_name).get(rank, 0)
        # What is spare is asked again: a file or another page may have changed
        # the count since the table was filled.
        fresh = lists.one_row(self.conn, row.unique_name, self.cfg)
        if fresh is None or not fresh.spare.get(rank):
            self.refresh()
            return
        name = str(shown(row.name))
        if row.max_rank > 0:
            name = f"{name}, {cells.rank_word(rank)}"
        said = t("You have {held} now and {after} afterwards.", held=held,
                 after=held - 1)
        if not ask(self, t("Mark as gone?"), said,
                   t("Mark 1 {name} as gone?", name=name)):
            return
        source = holdings.source_of(self.conn, row.unique_name, rank)
        holdings.give_away(self.conn, row.unique_name, rank, 1)
        self.refresh()
        self.holdings_changed.emit()
        self.booked.say(
            t("Marked as gone: {count} × {name}. You now have {after}.",
              count=1, name=name, after=held - 1),
            lambda: self._undo_gone(row.unique_name, rank, name, held, source))
        self._booked_of = (row.unique_name, rank, held - 1)

    def _undo_gone(self, unique_name: str, rank: int, name: str, before: int,
                   source: str | None) -> None:
        """Take "It's gone" back: the count and the source the row had. A count
        changed since is left alone."""
        if holdings.held(self.conn, unique_name).get(rank, 0) != before - 1:
            self._booked_of = None
            self.booked.say(t("Nothing was undone: the number of {name} has "
                              "changed since.", name=name))
            return
        holdings.set_count(self.conn, unique_name, rank, before,
                           source or "manual")
        self.refresh()
        self.holdings_changed.emit()
        self.booked.say(t("Undone. You have {count} × {name} again.",
                          count=before, name=name))
        self._booked_of = (unique_name, rank, before)

    # -- the message -------------------------------------------------------
    def message(self) -> str:
        """The message of the rows the table shows, in its order."""
        hidden = 0 if self.show_cheap else self.cheap
        return lists.message(self.shown_rows, self.kind, self.side, self.cfg,
                             hidden, as_of=_today())

    def _note(self, text: str) -> None:
        _say(self.copied_note, text)

    def _copy(self) -> None:
        text = self.message()
        QApplication.clipboard().setText(text)
        self._note(t("Copied ({count} characters). Paste it into the chat.",
                     count=len(text)))
        self.copy_button.setText(t("Copied"))
        QTimer.singleShot(
            COPIED_MS, self.copy_button,
            lambda: self.copy_button.setText(t("Copy message")))

    def _save(self) -> None:
        side = "i-offer" if self.side == OFFER else "i-want"
        what = "mods" if self.kind == "mod" else "arcanes"
        suggested = f"{what}-{side}-{_today():%Y-%m-%d}.md"  # i18n: a file name
        path = file_dialogs.save_file(
            self, t("Save the message as a text file"), suggested,
            t("Markdown (*.md);;All files (*)"))
        if not path:
            return
        try:
            with open(Path(path), "w", encoding="utf-8", newline="") as handle:
                handle.write(self.message())
        except OSError as exc:
            self._note(t("Could not write {path}: {error}", path=path,
                         error=str(exc)))
            return
        self._note(t("Saved the message to {path}.", path=path))
