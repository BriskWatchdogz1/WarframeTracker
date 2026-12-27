"""The two trading lists: Prime parts I want, and Prime parts I offer.

One class, two pages (`kind` is "want" or "offer"). What the lists contain is
decided in `wft/trading.py`; this page only filters, shows, books and copies.
The table, the data-age line and the message all read the same `Row` list, so a
number in the message cannot differ from the number on the screen.

Two things on the page write: "Got one" adds a piece through the function the
Collection page's "Add and correct" uses, and "It's gone" takes a spare piece
off the shelf through `trade_spare`, which refuses to go below what a set
still needs. Nothing here sells or sends anything; the user pastes the message.
"""
from __future__ import annotations

import datetime as dt
import time
from pathlib import Path

from PySide6.QtCore import QTimer, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel,
    QMessageBox, QPlainTextEdit, QPushButton, QScrollArea, QSpinBox,
    QTableWidgetItem, QVBoxLayout, QWidget,
)

from ui import file_dialogs, settings_io, theme
from ui.views.ducat_view import GONE, GONE_HEADER, _action, _clickable
from ui.widgets.filter_chips import ALL, FilterChips, FlowRow
from ui.widgets.booked_line import BookedLine
from ui.widgets.empty_state import nothing_yet
from ui.widgets.market_lookup import MarketLookup
from ui.widgets.tables import Sort, narrow, order_by, simple_table, sortable
from ui.widgets.messages import ask, plain
from ui.widgets.wide_combo import WideComboBox
from wft.ages import local_time
from wft.i18n import N_, dated, join, shown, t, tn
from wft.i18n import fill as filled
from wft import trading
from wft.data import db as dbq

#: Page name in the navigation -> kind.
PAGES = {N_("I want"): "want", N_("I offer"): "offer"}

GOT_ONE = N_("Got one")
#: "Got one" books nothing this soon after the booking before it. The rows move
#: up under the pointer, so a quick second click would book a different part;
#: clicks that queued up while the table was rebuilt count too.
GOT_ONE_PAUSE_S = 0.7
#: Highest value of the "I want" limit; 0 is no limit.
MAX_MISSING_LIMIT = 20

_NOTHING_TO_COPY = N_("Nothing to copy: no part matches the filters.")
#: How long "Copy message" reads "Copied" after a click.
COPIED_MS = 2000


def _now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def _today() -> dt.date:
    return dt.date.today()


def age_words(stamp: str | None, now: dt.datetime | None = None) -> str:
    """"today", "yesterday", "3 d ago" for a stored UTC time; "" without one."""
    return trading.age_words(stamp, now or _now())


def _parse(stamp: str | None) -> dt.datetime | None:
    return trading._stamp(stamp)


def _when(stamp: str | None, missing: str) -> str:
    when = _parse(stamp)
    if when is None:
        return missing
    return t("{date} ({age})", date=dated(local_time(when)), age=age_words(stamp))


class TradingView(MarketLookup, QWidget):
    #: Something was written to the inventory: the window's status line.
    holdings_changed = Signal()

    _hidden_sets = 0          # sets the "I want" limit hides, set by `rows`

    def __init__(self, cfg, kind: str, parent=None):
        super().__init__(parent)
        if kind not in ("want", "offer"):
            raise ValueError(f"kind is 'want' or 'offer', not {kind!r}")
        self.cfg = cfg
        self.kind = kind
        #: When the last "Got one" was done, `time.monotonic`.
        self._booked_at: float | None = None
        self.conn = dbq.connect(cfg.db_path)
        dbq.assert_usable(self.conn)
        self.init_market_lookup()
        #: The header order of the table, kept here because the table is built
        #: again on every refresh.
        self._order = {"column": 0, "descending": False}
        #: Whether the user has set "Include parts without a price" themselves;
        #: until then it follows the limit, as the core's default does.
        self._unpriced_touched = False
        self._rows: list = []
        self._building = True
        self._build_ui()
        self._building = False
        # Built empty; `MainWindow.select` refreshes the page on the way in.

    # -- plumbing ---------------------------------------------------------
    def _build_ui(self) -> None:
        want = self.kind == "want"
        outer = QVBoxLayout(self)
        outer.setContentsMargins(*theme.page_margins())
        outer.setSpacing(theme.px(0.55))

        title = QLabel(t("I want") if want else t("I offer"))
        title.setObjectName("ViewTitle")
        outer.addWidget(title)
        subtitle = QLabel(
            t("Prime sets you are missing parts of, as a message for the "
              "trading chat.") if want else
            t("Prime parts no set of yours needs, as a message for the "
              "trading chat."))
        subtitle.setObjectName("ViewSubtitle")
        subtitle.setWordWrap(True)
        outer.addWidget(subtitle)
        self.booked = BookedLine()
        outer.addWidget(self.booked)

        body = QVBoxLayout()
        body.setSpacing(theme.px(0.9))
        inner = QWidget()
        inner.setLayout(body)
        scroll = QScrollArea()
        scroll.setWidget(inner)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        outer.addWidget(scroll, 1)

        self.age_label = QLabel("")
        self.age_label.setWordWrap(True)
        self.age_label.setStyleSheet(f"color: {theme.TEXT_DIM};")
        body.addWidget(self.age_label)

        body.addLayout(self._build_filters())

        self.price_holder = QVBoxLayout()
        self.price_holder.setContentsMargins(0, 0, 0, 0)
        body.addLayout(self.price_holder)

        self.table_holder = QVBoxLayout()
        self.table_holder.setContentsMargins(0, 0, 0, 0)
        body.addLayout(self.table_holder)

        body.addWidget(self._build_message())
        body.addStretch(1)

    def _build_filters(self) -> QVBoxLayout:
        want = self.kind == "want"
        layout = QVBoxLayout()
        layout.setSpacing(theme.px(0.45))

        row = FlowRow(spacing=theme.px(0.4))
        if want:
            row.add(QLabel(t("Sets missing at most")))
            self.limit_spin = QSpinBox()
            self.limit_spin.setRange(0, MAX_MISSING_LIMIT)
            self.limit_spin.setValue(
                self._stored_int("max_missing", 2, 0, MAX_MISSING_LIMIT))
            row.add(self.limit_spin)
            row.add(QLabel(t("parts (0 = no limit)")))
        else:
            row.add(QLabel(t("Cheapest seller asks at most")))
            self.limit_spin = QSpinBox()
            self.limit_spin.setRange(0, 9999)
            self.limit_spin.setValue(self._stored_int("max_platinum", 0, 0, 9999))
            row.add(self.limit_spin)
            row.add(QLabel(t("platinum (0 = no limit)")))
        # Typing a number commits on Enter or leaving the field; the arrows
        # commit at once. So a value being typed is never written half-way.
        self.limit_spin.setKeyboardTracking(False)
        self.limit_spin.valueChanged.connect(self._limit_changed)
        layout.addWidget(row)

        self.hidden_label = QLabel("")
        self.hidden_label.setWordWrap(True)
        self.hidden_label.setStyleSheet(f"color: {theme.TEXT_DIM};")
        self.hidden_label.setVisible(False)
        layout.addWidget(self.hidden_label)

        if want:
            self.unmastered_box = QCheckBox(
                t("Only sets I have not mastered"))
            self.unmastered_box.setChecked(True)
            self.vaulted_box = QCheckBox(t("Vaulted only"))
            for box in (self.unmastered_box, self.vaulted_box):
                box.toggled.connect(self._filters_changed)
                layout.addWidget(box)
        else:
            self.unpriced_box = QCheckBox(t("Include parts without a price"))
            self.unpriced_box.setChecked(not self.limit_spin.value())
            self.unpriced_box.clicked.connect(self._unpriced_clicked)
            self.unpriced_box.toggled.connect(self._filters_changed)
            layout.addWidget(self.unpriced_box)

        self.chips = FilterChips([(key, shown(word)) for key, word
                                  in trading.CATEGORIES.items()])
        self.chips.changed.connect(self._filters_changed)
        layout.addWidget(self.chips)

        row = FlowRow(spacing=theme.px(0.4))
        row.add(QLabel(t("Trade for")))
        self.trade_combo = WideComboBox()
        for value, label in trading.TRADE_FOR.items():
            self.trade_combo.addItem(shown(label), value)
        stored = trading.trade_for_or_default(
            self.cfg.get(f"trading.{self.kind}_trade_for", trading.DEFAULT_TRADE_FOR))
        self.trade_combo.setCurrentIndex(self.trade_combo.findData(stored))
        self.trade_combo.currentIndexChanged.connect(self._trade_for_changed)
        row.add(self.trade_combo)
        layout.addWidget(row)
        # Which parts have no price yet, when platinum is in the message.
        self.price_hint = QLabel("")
        self.price_hint.setWordWrap(True)
        self.price_hint.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(self.price_hint)
        return layout

    def _build_message(self) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(*theme.card_margins())
        layout.setSpacing(theme.px(0.6))
        heading = QLabel(t("Message"))
        heading.setObjectName("CardHeading")
        layout.addWidget(heading)
        language = QLabel(t("The message and the web page are written in "
                            "English, because other players read them."))
        language.setWordWrap(True)
        language.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(language)

        self.preview = QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setLineWrapMode(QPlainTextEdit.WidgetWidth)
        self.preview.setMinimumHeight(theme.px(11))
        layout.addWidget(self.preview)

        row = QHBoxLayout()
        self.copy_button = QPushButton(t("Copy message"))
        self.copy_button.setObjectName("Primary")
        self.copy_button.clicked.connect(self._copy)
        self.csv_button = QPushButton(t("Save as CSV..."))
        self.csv_button.clicked.connect(self._save_csv)
        self.html_button = QPushButton(t("Save as HTML..."))
        self.html_button.clicked.connect(self._save_html)
        self.browser_button = QPushButton(t("Open in browser"))
        self.browser_button.clicked.connect(self._open_in_browser)
        self.copy_note = QLabel("")
        self.copy_note.setWordWrap(True)
        self.copy_note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        # Right beside the button and in the colour of a success: in grey under
        # the second row of buttons the "Copied" went unseen.
        self.copied_note = QLabel("")
        self.copied_note.setWordWrap(True)
        self.copied_note.setStyleSheet(theme.text("body", theme.GOOD, 600))
        row.addWidget(self.copy_button)
        row.addWidget(self.copied_note, 1)
        layout.addLayout(row)
        # A second row: four buttons in one do not fit at the largest text size.
        files = FlowRow(spacing=theme.px(0.4))
        for button in (self.csv_button, self.html_button, self.browser_button):
            files.add(button)
        layout.addWidget(files)
        layout.addWidget(self.copy_note)
        hint = QLabel(t(
            "Save as CSV opens in a spreadsheet; Save as HTML makes a page to "
            "look at, print or send. Open in browser writes that page to "
            "{path}, replacing it each time.", path=self._browser_path()))
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(hint)
        return card

    # -- the settings ------------------------------------------------------
    def _stored_int(self, key: str, default: int, low: int, high: int) -> int:
        value = self.cfg.get(f"trading.{key}", default)
        return max(low, min(high, value)) if isinstance(value, int) else default

    def _save(self, key: str, value) -> None:
        try:
            settings_io.save_value(self.cfg, "trading", key, value)
        except OSError as exc:
            self.copy_note.setText(t("Could not save the setting: {error}",
                                     error=str(exc)))

    def trade_for(self) -> str:
        """The setting the message follows: "ducats", "platinum" or "both"."""
        return trading.trade_for_or_default(self.trade_combo.currentData())

    def _trade_for_changed(self, _index: int) -> None:
        if self._building:
            return
        name = f"{self.kind}_trade_for"
        stored = trading.trade_for_or_default(
            self.cfg.get(f"trading.{name}", trading.DEFAULT_TRADE_FOR))
        if self.trade_for() != stored:
            self._save(name, self.trade_for())
        self._update_preview()

    def _limit_changed(self, value: int) -> None:
        if self._building:
            return
        self._save("max_missing" if self.kind == "want" else "max_platinum", value)
        if self.kind == "offer" and not self._unpriced_touched:
            # The core's default: parts without a price stay when there is no
            # limit, go when there is one.
            self.unpriced_box.blockSignals(True)
            self.unpriced_box.setChecked(not value)
            self.unpriced_box.blockSignals(False)
        self._filters_changed()

    def _unpriced_clicked(self, _checked: bool) -> None:
        self._unpriced_touched = True

    # -- the rows -----------------------------------------------------------
    def _categories(self):
        active = self.chips.active()
        return None if ALL in active else active

    def rows(self) -> list:
        """The list as the filters leave it, in the order of the message."""
        if self.kind == "want":
            rows, self._hidden_sets = trading.want_list(
                self.conn, max_missing=self.limit_spin.value(),
                only_unmastered=self.unmastered_box.isChecked(),
                categories=self._categories(),
                vaulted_only=self.vaulted_box.isChecked())
            return rows
        return trading.offer_rows(
            self.conn, max_platinum=self.limit_spin.value(),
            include_unpriced=self.unpriced_box.isChecked(),
            categories=self._categories())

    def rows_before_price_filter(self) -> list:
        """The list a price lookup counts: the price filter can only see
        prices that exist, so it must not decide which parts get asked."""
        if self.kind == "want":
            return self.rows()
        return trading.offer_rows(self.conn, max_platinum=0,
                                  include_unpriced=True,
                                  categories=self._categories())

    def csv_text(self, rows: list | None = None) -> str:
        return trading.to_csv(self._rows if rows is None else rows, self.kind)

    def html_text(self, rows: list | None = None) -> str:
        """The web page for the rows on screen, in the active theme's colours."""
        return trading.to_html(
            self._rows if rows is None else rows, self.kind,
            trade_for=self.trade_for(), max_missing=self._max_missing(),
            as_of=_today(), now=_now(),
            colours={"bg": theme.BG, "card": theme.BG_CARD, "border": theme.BORDER,
                     "text": theme.TEXT, "dim": theme.TEXT_DIM,
                     "accent": theme.ACCENT})

    def message(self, rows: list | None = None) -> str:
        return trading.to_markdown(
            self.rows() if rows is None else rows, self.kind,
            trade_for=self.trade_for(), max_missing=self._max_missing(),
            as_of=_today())

    def _max_missing(self) -> int:
        return self.limit_spin.value() if self.kind == "want" else 2

    # -- showing it ----------------------------------------------------------
    def _filters_changed(self, *_args) -> None:
        if not self._building:
            self.refresh()

    def refresh(self) -> None:
        self._market_widgets = {}
        _empty(self.price_holder)
        _empty(self.table_holder)

        age = trading.data_age(self.conn)
        self.age_label.setText(t(
            "Stock last changed: {stock}. Mastery last imported: {mastery}. "
            "Import first if either is old.",
            stock=_when(age.stock_changed, t("never recorded")),
            mastery=_when(age.mastery_imported, t("not recorded yet"))))

        rows = self.rows()
        self._show_hidden_sets()
        self.price_holder.addWidget(self._market_row(
            [r.part_unique for r in self.rows_before_price_filter()], "list"))
        self._table(rows)

        self._rows = rows
        self._update_preview()
        self.copy_note.setText(
            "" if rows else nothing_yet(self.conn) or shown(_NOTHING_TO_COPY))
        self.copied_note.setText("")

    def _show_hidden_sets(self) -> None:
        """"I want": how many sets the limit hides, from the same call as the rows."""
        hidden = self._hidden_sets if self.kind == "want" else 0
        self.hidden_label.setText(
            tn("{n} more set(s) miss more than {limit} parts; 0 lists them all.",
               "{n} more set(s) miss more than {limit} parts; 0 lists them all.",
               hidden, limit=self.limit_spin.value()) if hidden else "")
        self.hidden_label.setVisible(bool(hidden))

    def _update_preview(self, *_args) -> None:
        """The message for the rows on screen; the setting does not refilter."""
        self.preview.setPlainText(self.message(self._rows))
        # From the lookup button's own plan, so "asks for them" is never said
        # beside a button that would not ask.
        self.price_hint.setText(
            shown(trading.price_hint(self._rows, self._lookup_plan(
                [r.part_unique for r in self._rows])))
            if self.trade_for() != "ducats" else "")
        for button in (self.copy_button, self.csv_button, self.html_button,
                       self.browser_button):
            button.setEnabled(bool(self._rows))

    def _why_empty(self) -> str:
        """Why the table has no row: nothing there yet, nothing to list at
        all, or the filters hiding what there is."""
        reason = nothing_yet(self.conn)
        if reason:
            return reason
        if self.kind == "want":
            if not trading.want_list(self.conn, max_missing=0,
                                     only_unmastered=False)[0]:
                return t("You are not missing a part of any Prime set.")
        elif not trading.offer_rows(self.conn, max_platinum=0,
                                    include_unpriced=True):
            return t("No spare Prime part: every part you hold is still "
                     "needed by a set of yours.")
        return t("No part matches the filters.")

    def _table(self, rows: list) -> None:
        want = self.kind == "want"
        if not rows:
            note = QLabel(self._why_empty())
            note.setWordWrap(True)
            note.setStyleSheet(f"color: {theme.TEXT_FAINT};")
            self.table_holder.addWidget(note)
            return

        headers = [t("Category"), t("Item"), t("Part"), t("Count"), t("Ducats"),
                   t("Platinum"), t("Set")] + ([t("Needs")] if want else []) + [
                   t("Got it?") if want else shown(GONE_HEADER)]
        listed = list(rows)
        table = simple_table(headers, len(listed), stretch=1, scroll_x=True)
        # Item, part and what is needed shorten; the category goes first (the
        # chips above choose by it), then "Needs" and "Set" (the item's window
        # says both), then the two prices. Item, part, count and the button
        # stay.
        narrow(table, shrink=(1, 2) + ((7,) if want else ()),
               drop=(0,) + ((7,) if want else ()), last=(6, 4, 5))
        rank = {key: i for i, key in enumerate(trading.CATEGORIES)}
        needs = trading.TEXTS["needs"]

        # The table shows the game's names; the message, the files and what
        # goes to the market stay English.
        game = dbq.game_names(self.cfg, self.conn)

        def part_name(row) -> str:
            if not game.active:
                return row.part
            found = self.conn.execute(
                "SELECT name FROM parts WHERE unique_name = ?",
                (row.part_unique,)).fetchone()
            return game.short(found["name"], row.item) if found else row.part

        parts = {row.part_unique: part_name(row) for row in listed}

        def need_text(row) -> str:
            return join(", ", [filled(needs, n=n, item=game(item))
                               for n, item in row.needs])

        columns = {
            0: Sort(lambda r: rank[r.category]),
            1: Sort(lambda r: game.key(r.item)),
            2: Sort(lambda r: parts[r.part_unique].lower()),
            3: Sort(lambda r: r.count, descending_first=True),
            4: Sort(lambda r: r.ducats or 0, descending_first=True),
            5: Sort(lambda r: -1 if r.sell_min is None else r.sell_min,
                    descending_first=True),
            6: Sort(lambda r: r.held / r.total if r.total else 0,
                    descending_first=True),
        }
        if want:
            columns[7] = Sort(need_text)
        owners = [None] * len(listed)

        def fill() -> None:
            order_by(listed, columns, self._order,
                     tiebreak=lambda r: (rank[r.category], game.key(r.item)))
            owners[:] = [{"unique": r.item_unique, "name": r.item}
                         for r in listed]
            for index, row in enumerate(listed):
                cells = [
                    shown(trading.CATEGORIES[row.category]), game(row.item),
                    parts[row.part_unique],
                    f"x{row.count}",
                    str(row.ducats) if row.ducats else "—",
                    self._platinum_text(row), f"{row.held}/{row.total}"]
                if want:
                    cells.append(shown(need_text(row)))
                for column, text in enumerate(cells):
                    cell = QTableWidgetItem(text)
                    if column == 5 and row.sell_min is not None:
                        cell.setForeground(QColor(theme.ACCENT))
                    elif text == "—":
                        cell.setForeground(QColor(theme.TEXT_FAINT))
                    table.setItem(index, column, cell)
                button = _action(GOT_ONE if want else GONE)
                if want:
                    button.setToolTip(t("Adds 1 of this part to your stock; "
                                        "Undo above takes it back."))
                table.setItem(index, len(headers) - 1, button)

        fill()
        _clickable(self, table, owners)
        table.cellClicked.connect(
            lambda row, column: (self._act(listed[row])
                                 if column == len(headers) - 1 else None))
        table.setToolTip(t("Click an item to see its set, a heading to reorder, "
                           "or the last column once it is booked"))
        sortable(table, columns, self._order, fill)
        self.table_holder.addWidget(table)

    @staticmethod
    def _platinum_text(row) -> str:
        if row.sell_min is None:
            return "—"
        return t("{price}p · {age}", price=row.sell_min,
                 age=age_words(row.price_at))

    # -- the actions ----------------------------------------------------------
    def _act(self, row) -> None:
        if self.kind == "want":
            self._got_one(row)
        else:
            self._gone(row)

    def _got_one(self, row) -> None:
        """One more of this part, written the way "Add and correct" writes it.

        The count written is everything held plus one, a built copy included:
        a piece that is itself an item (Bronco Prime inside Akbronco Prime)
        is kept as that item, and its row here replaces the item's count."""
        if (self._booked_at is not None
                and time.monotonic() - self._booked_at < GOT_ONE_PAUSE_S):
            return
        unique = row.part_unique
        held = dbq.owned_count(self.conn, unique)
        source = dbq.source_of(self.conn, "part", unique)
        name = self._part_name(row)
        self._write_count(unique, held + 1)
        self.booked.say(
            t("Booked: 1 × {name}. You now have {count}.", name=name,
              count=held + 1),
            lambda: self._undo_got_one(unique, name, held, source))
        self._booked_at = time.monotonic()

    def _write_count(self, part_unique: str, count: int,
                     source: str = "manual") -> None:
        dbq.set_part_count(self.conn, part_unique, count, source)
        self.refresh()
        self.holdings_changed.emit()

    def _undo_got_one(self, part_unique: str, name: str, before: int,
                      source: str | None) -> None:
        """Take "Got one" back: the count and the source the row had before.
        A count changed since the booking is left alone. The source is what a
        later import reads to work out what a recording covered, so it goes
        back with the count."""
        if dbq.owned_count(self.conn, part_unique) != before + 1:
            self.booked.say(t("Nothing was undone: the number of {name} has "
                              "changed since.", name=name))
            return
        self._write_count(part_unique, before, source or "manual")
        self.booked.say(t("Undone. You have {count} × {name} again.",
                          count=before, name=name))

    def _part_name(self, row) -> str:
        """The part as the page's questions and lines name it."""
        game = dbq.game_names(self.cfg, self.conn)
        found = self.conn.execute("SELECT name FROM parts WHERE unique_name = ?",
                                  (row.part_unique,)).fetchone()
        return (game(found["name"]) if game.active and found
                else f"{row.item} {row.part}")

    def _gone(self, row) -> None:
        """One spare piece left the shelf; the floor is `trade_spare`'s."""
        held = dbq.owned_count(self.conn, row.part_unique)
        name = self._part_name(row)
        said = t("You have {held} now and {after} afterwards.", held=held,
                 after=held - 1) + " " + tn(
            "It is your only spare copy. What its set still needs stays on "
            "the shelf.",
            "1 of your {n} spare copies goes. What its set still needs stays "
            "on the shelf.", row.count)
        if not ask(self, t("Mark as gone?"), said,
                   t("Mark 1 {name} as gone?", name=name)):
            return
        dbq.trade_spare(self.conn, row.part_unique, 1, "manual")
        self.refresh()
        self.holdings_changed.emit()
        self.booked.say(t("Marked as gone: {count} × {name}. You now have "
                          "{after}.", count=1, name=name, after=held - 1))

    def _suggested(self, extension: str) -> str:
        name = "i-want" if self.kind == "want" else "i-offer"
        return f"{name}-{_today():%Y-%m-%d}.{extension}"  # i18n: a file name

    def _browser_path(self) -> Path:
        name = "i-want" if self.kind == "want" else "i-offer"
        return self.cfg.data_dir_path() / "trading" / f"{name}.html"

    def _write(self, path: Path, text: str) -> bool:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            # newline="": the text is written as made, no line-end conversion.
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
        except OSError as exc:
            self.copy_note.setText(t("Could not write {path}: {error}",
                                     path=path, error=str(exc)))
            return False
        return True

    def _save_csv(self) -> None:
        path = file_dialogs.save_file(
            self, t("Save the list as CSV"), self._suggested("csv"),
            t("CSV (*.csv);;All files (*)"))
        if path and self._write(Path(path), self.csv_text()):
            self.copy_note.setText(tn("Saved {n} row(s) to {path}.",
                                      "Saved {n} row(s) to {path}.",
                                      len(self._rows), path=path))

    def _save_html(self) -> None:
        path = file_dialogs.save_file(
            self, t("Save the list as a web page"), self._suggested("html"),
            t("Web page (*.html);;All files (*)"))
        if path and self._write(Path(path), self.html_text()):
            self.copy_note.setText(t("Saved the page to {path}.", path=path))

    def _open_in_browser(self) -> None:
        path = self._browser_path()
        if not self._write(path, self.html_text()):
            return
        self.copy_note.setText(file_dialogs.open_in_desktop(path)
                               or t("Opened {path}", path=path))

    def _copy(self) -> None:
        text = self.preview.toPlainText()
        # Only text/plain: the chat renders Markdown itself, and a rich-text
        # flavour would paste as formatting instead. `setText` makes exactly
        # that; a QMimeData of our own made the process end in a segmentation
        # fault under the offscreen platform.
        QApplication.clipboard().setText(text)
        self.copied_note.setText(t("Copied ({count} characters). "
                                   "Paste it into the chat.", count=len(text)))
        # The button answers too, for a moment, where the eye already is.
        self.copy_button.setText(t("Copied"))
        QTimer.singleShot(
            COPIED_MS, lambda: self.copy_button.setText(t("Copy message")))


def _empty(layout) -> None:
    while layout.count():
        child = layout.takeAt(0)
        widget = child.widget()
        if widget is not None:
            widget.deleteLater()
