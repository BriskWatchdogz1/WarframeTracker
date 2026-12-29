"""The Mods and Arcanes pages under Collection: what is held of each, both
prices, and a hand correction per row.

One class for both kinds. The rows are `wft.upgrades.lists.collection_rows`,
the words of their cells `ui.widgets.upgrade_cells`, and a correction is
written by `wft.upgrades.holdings`: the page counts nothing itself.
"""
from __future__ import annotations

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QComboBox, QDialog, QFrame, QLabel, QLineEdit, QPushButton, QScrollArea,
    QSpinBox, QTableWidgetItem, QVBoxLayout, QWidget,
)

from ui import theme
from ui.widgets import upgrade_cells as cells
from ui.widgets.empty_state import NO_DATA
from ui.widgets.filter_chips import ALL, FieldRow, FilterChips
from ui.widgets.tables import (
    Sort, keep_rows, narrow, order_by, simple_table, sortable,
)
from ui.widgets.words import kind_word
from ui.workers import price_rotation
from wft.ages import local_time
from wft.data import db as dbq
from wft.i18n import dated, grouped, shown, t, tn
from wft.upgrades import catalogue, holdings, lists

#: The rows the table keeps in a window too low for the whole page, which then
#: scrolls instead of squeezing the table away.
LEAST_ROWS = 6
#: The least width of the name column in ems of the text: enough to tell the
#: things apart where the window is narrow. The arcane table has a column of
#: words more, so it affords a little less.
NAME_EM = {"mod": 12, "arcane": 11}

OWNED, MISSING, DOUBLE = "owned", "missing", "double"


class CorrectDialog(QDialog):
    """What is held of one thing, rank by rank, set by hand: the words and the
    way of "Add and correct"."""

    #: Something was written.
    saved = Signal()

    def __init__(self, connection, cfg, unique_name: str, parent=None):
        super().__init__(parent)
        self.conn = connection
        self.cfg = cfg
        self.unique_name = unique_name
        row = lists.one_row(connection, unique_name, cfg)
        #: Charges, not ranks: one count, kept unranked.
        self.ranked = row.special != "requiem"
        self.name = str(shown(row.name))
        self.kind = row.kind
        self.setWindowTitle(self.name)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(*theme.card_margins())
        layout.setSpacing(theme.px(0.7))
        heading = QLabel(t("Add or update an entry"))
        heading.setObjectName("CardHeading")
        layout.addWidget(heading)
        name = QLabel(self.name)
        name.setTextFormat(Qt.PlainText)
        name.setWordWrap(True)
        layout.addWidget(name)

        self.rank_combo = QComboBox()
        if self.ranked:
            for rank in range(row.max_rank + 1):
                self.rank_combo.addItem(t("Rank {rank}", rank=rank), rank)
            self.rank_combo.addItem(t("rank not known"), holdings.UNKNOWN_RANK)
        else:
            self.rank_combo.addItem(t("charges"), 0)
        start = max(row.held, default=0)
        if row.special == "operator" and not row.held:
            start = holdings.UNKNOWN_RANK
        if not self.ranked:
            start = 0
        self.rank_combo.setCurrentIndex(max(self.rank_combo.findData(start), 0))

        self.count_spin = QSpinBox()
        self.count_spin.setRange(0, holdings.MOST_IN_FIELD)
        self.count_spin.setPrefix("= ")
        # Each rank has its own number: "in total" had people enter the sum.
        self.count_spin.setToolTip(
            t("How many you hold at this rank, not how many to add")
            if self.ranked else
            t("How many you hold in total, not how many to add"))
        self.save_button = QPushButton(t("Save"))
        self.save_button.setObjectName("Primary")
        self.save_button.setDefault(True)
        self.save_button.clicked.connect(self.save)
        layout.addWidget(FieldRow(self.rank_combo, self.count_spin,
                                  self.save_button, least=theme.px(12),
                                  spacing=theme.px(0.4)))

        self.holding_label = QLabel()
        self.feedback = QLabel()
        for label in (self.holding_label, self.feedback):
            label.setWordWrap(True)
            label.setTextFormat(Qt.PlainText)
            label.setStyleSheet(f"color: {theme.TEXT_DIM};")
            layout.addWidget(label)
        close = QPushButton(t("Close"))
        close.setAutoDefault(False)
        close.clicked.connect(self.accept)
        layout.addWidget(close, 0, Qt.AlignRight)
        layout.addStretch(1)
        self.setMinimumWidth(theme.px(30))

        self.rank_combo.currentIndexChanged.connect(self._show_holding)
        self._show_holding()

    def showEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().showEvent(event)
        self._fit()

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._fit()

    def _fit(self) -> None:
        """As high as the words need at this width. Qt sizes a window once
        and not again for wrapped text that has grown since."""
        if not self.isVisible():
            return
        layout = self.layout()
        layout.activate()
        need = layout.totalHeightForWidth(self.width())
        if need != self.minimumHeight() or need != self.height():
            self.setMinimumHeight(need)
            self.resize(self.width(), need)

    def _held(self) -> int:
        held = holdings.held(self.conn, self.unique_name)
        if not self.ranked:
            return sum(held.values())
        return held.get(self.rank_combo.currentData(), 0)

    def _label(self) -> str:
        if not self.ranked:
            return self.name
        return f"{self.name}, {cells.rank_word(self.rank_combo.currentData())}"

    def _show_holding(self, *_args) -> None:
        held = self._held()
        self.holding_label.setText(t(
            "On record: {label} ({kind}) — {held}. Save writes the number on "
            "the right, so use the arrow to add one.",
            label=self._label(), kind=shown(kind_word(self.kind)), held=held))
        self.count_spin.setValue(held)
        self._fit()

    def save(self) -> None:
        self.count_spin.interpretText()
        count = self.count_spin.value()
        rank = self.rank_combo.currentData()
        write = holdings.set_count if self.ranked else holdings.set_only
        try:
            write(self.conn, self.unique_name, rank, count, "manual")
        except ValueError:
            # The game data changed under the open window.
            self.feedback.setText(t("Nothing called {name}.", name=self.name))
            self._fit()
            return
        label = self._label()
        self._show_holding()
        self.feedback.setText(t("{label}: removed", label=label) if not count
                              else f"{label}: x{count}")
        self.feedback.setStyleSheet(f"color: {theme.GOOD};")
        self._fit()
        self.saved.emit()


class UpgradesView(QWidget):
    #: Something was written to the inventory: the window's status line.
    holdings_changed = Signal()

    def __init__(self, cfg, kind: str, parent=None):
        super().__init__(parent)
        self.cfg = cfg
        self.kind = kind
        self.conn = dbq.connect(cfg.db_path)
        # A file that is no database opens without a word and fails at the
        # first read. Read here, so that the page is not built at all and the
        # window puts its placeholder there, as for every other page.
        self.conn.execute("SELECT 1 FROM upgrades LIMIT 1").fetchone()
        #: Every row of the kind, and those the table shows, in its order.
        self.rows: list[lists.Row] = []
        self.shown_rows: list[lists.Row] = []
        self.table = None
        self._filter = ALL
        self._order = {"column": 0, "descending": False}
        #: Whether the table is too narrow for the long price cells.
        self._compact = False
        self._search_timer = QTimer(self)
        self._search_timer.setSingleShot(True)
        self._search_timer.setInterval(200)
        self._search_timer.timeout.connect(self._fill)
        self._build_ui()
        price_rotation.shared(cfg).fetched.connect(self._price_fetched)

    def _build_ui(self) -> None:
        mods = self.kind == "mod"
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(*theme.page_margins())
        layout.setSpacing(theme.px(0.55))

        title = QLabel(t("Mods") if mods else t("Arcanes"))
        title.setObjectName("ViewTitle")
        layout.addWidget(title)
        said = [t("Double-click a row to correct what you hold of it.")]
        if not mods:
            said.append(t("A ranked arcane counts as the unranked copies it "
                          "holds."))
        subtitle = QLabel(" ".join(said))
        subtitle.setObjectName("ViewSubtitle")
        subtitle.setWordWrap(True)
        layout.addWidget(subtitle)

        self.head = QLabel()
        self.head.setWordWrap(True)
        layout.addWidget(self.head)
        self.hint = QLabel()
        self.hint.setWordWrap(True)
        self.hint.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(self.hint)

        self.chips = FilterChips([
            (OWNED, t("Owned")), (MISSING, t("Missing")),
            (DOUBLE, t("Duplicates") if mods else t("Spare"))])
        self.chips.changed.connect(self._choose)
        layout.addWidget(self.chips)

        self.search = QLineEdit()
        self.search.setPlaceholderText(t("Search mods...") if mods
                                       else t("Search arcanes..."))
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(lambda: self._search_timer.start())
        layout.addWidget(self.search)

        self.none_label = QLabel(t("No matches."))
        self.none_label.setStyleSheet(f"color: {theme.TEXT_DIM};")
        self.none_label.hide()
        layout.addWidget(self.none_label)
        self.table_stack = QVBoxLayout()
        layout.addLayout(self.table_stack, 1)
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

    # -- reading -----------------------------------------------------------
    def refresh(self) -> None:
        self.rows = lists.collection_rows(self.conn, self.kind, self.cfg)
        self._show_head()
        self._fill()

    def _show_head(self) -> None:
        if not self.rows:
            self.head.setText("")
            self.head.hide()             # an empty line would leave a gap
            self.hint.setText(str(shown(NO_DATA)))
            self.hint.setVisible(True)
            return
        totals = holdings.totals(self.conn, self.kind)
        counted = (t("{owned} of {total} owned", owned=grouped(totals.owned),
                     total=grouped(totals.collectable))
                   if self.kind == "mod" else
                   t("{owned} of {total} collected",
                     owned=grouped(totals.owned),
                     total=grouped(totals.collectable)))
        # The unit of the column: an arcane's unranked copies, not its cards.
        copies = sum(cells.copies(row, self.cfg) for row in self.rows)
        parts = [counted, tn("{n} copy", "{n} copies", copies)]
        moment = local_time(totals.read_at)
        if moment:
            parts.append(t("read {date}", date=dated(moment.date())))
        self.head.setText(" · ".join(parts))
        self.head.show()
        nothing = not copies
        self.hint.setText(t(
            "Nothing is recorded yet. Double-click a row to enter what you "
            "hold, or read a file in with the command "
            "“wf upgrades import FILE”.") if nothing else "")
        self.hint.setVisible(nothing)

    def _choose(self, keys: set) -> None:
        """One filter at a time: the chip pressed last."""
        new = keys - {ALL, self._filter}
        self._filter = next(iter(new)) if new else (
            self._filter if self._filter in keys and len(keys) == 1 else ALL)
        self.chips.choose({self._filter})
        self._fill()

    def _visible(self) -> list[lists.Row]:
        wanted = {OWNED: lambda row: bool(row.held),
                  MISSING: lambda row: row.missing > 0,
                  DOUBLE: lambda row: bool(row.spare)}.get(self._filter)
        text = self.search.text().strip()
        return [row for row in self.rows
                if (wanted is None or wanted(row))
                and (not text or dbq.name_matches(
                    text, [row.name, str(shown(row.name))]))]

    # -- the table ---------------------------------------------------------
    def _columns(self) -> list[tuple]:
        """(heading, cell text or item of a row, sort)."""
        def price(at_max):
            def key(row):
                found = cells.price_quote(row, at_max, self.cfg).platinum
                return -1 if found is None else found
            return (t("Max rank") if at_max else t("Rank 0"),
                    lambda row: cells.price_item(row, at_max, self.cfg,
                                                 self._compact),
                    Sort(key, descending_first=True))

        name = (t("Mod") if self.kind == "mod" else t("Arcane"),
                lambda row: str(shown(row.name)),
                Sort(lambda row: str(shown(row.name)).casefold()))
        most = (t("Max"), cells.max_text,
                Sort(lambda row: row.max_rank, descending_first=True))
        have = (t("Have"), cells.have_text,
                Sort(lambda row: (bool(row.held), max(row.held, default=-2)),
                     descending_first=True))
        copies = (t("Copies"),
                  lambda row: (str(grouped(cells.copies(row, self.cfg)))
                               if row.held else cells.NO_FIGURE),
                  Sort(lambda row: cells.copies(row, self.cfg),
                       descending_first=True))
        if self.kind == "mod":
            kind = (t("Type"), cells.type_text,
                    Sort(lambda row: cells.type_text(row).casefold()))
            return [name, kind, most, have, copies, price(False), price(True)]
        more = (t("To max rank"), lambda row: cells.to_max_text(row, self.cfg),
                Sort(lambda row: (row.special is None, -row.missing,
                                  cells.arcane_units(row.spare, self.cfg)),
                     descending_first=True))
        return [name, most, have, copies, more, price(False), price(True)]

    def _fill(self) -> None:
        """A new table for the rows the filter and the search leave."""
        self._search_timer.stop()
        old, place, chosen = self.table, 0, None
        if old is not None:
            place = old.verticalScrollBar().value()
            chosen = self._unique_at(old.currentRow())
            self.table_stack.removeWidget(old)
            old.setParent(None)
            old.deleteLater()
            self.table = None
        self.shown_rows = self._visible()
        self.none_label.setVisible(bool(self.rows) and not self.shown_rows)
        if not self.shown_rows:
            return
        columns = self._columns()
        sorts = {index: column[2] for index, column in enumerate(columns)}
        table = simple_table([column[0] for column in columns],
                             len(self.shown_rows), fit=False)
        self.table = table

        def fill():
            order_by(self.shown_rows, sorts, self._order,
                     tiebreak=lambda row: (row.name.casefold(),
                                           row.unique_name))
            self._write_cells(table, columns)

        fill()
        sortable(table, sorts, self._order, fill)
        name_floor = {0: NAME_EM[self.kind]}
        compact = lambda short: self._write_prices(table, short)
        # Where even the columns that stay are too wide, in a language of
        # long words or with large text, the price at maximum rank goes
        # before the table scrolls sideways: rank 0 is the price every thing
        # can have, and the tooltip of that cell then says both.
        max_price = (len(columns) - 1,)
        if self.kind == "mod":
            # What is held says the number of copies as well.
            narrow(table, shrink=(0, 3), drop=(1, 2, 4), last=max_price,
                   floors=name_floor, compact=compact)
        else:
            narrow(table, shrink=(0, 2), drop=(1, 3, 2), last=max_price,
                   floors=name_floor, compact=compact)
        keep_rows(table, LEAST_ROWS)
        table.cellDoubleClicked.connect(
            lambda row, _column: self._correct_later(row))
        for key in (Qt.Key_Return, Qt.Key_Enter):
            shortcut = QShortcut(QKeySequence(key), table)
            shortcut.setContext(Qt.WidgetShortcut)
            shortcut.activated.connect(
                lambda: self._correct_later(table.currentRow()))
        self.table_stack.addWidget(table, 1)
        for index, row in enumerate(self.shown_rows):
            if row.unique_name == chosen:
                table.selectRow(index)
                break
        if place:
            table.doItemsLayout()
            table.verticalScrollBar().setValue(place)

    def _write_cells(self, table, columns) -> None:
        table.setUpdatesEnabled(False)
        try:
            for index, row in enumerate(self.shown_rows):
                for column, (_label, make, _sort) in enumerate(columns):
                    value = make(row)
                    table.setItem(index, column,
                                  value if isinstance(value, QTableWidgetItem)
                                  else QTableWidgetItem(value))
        finally:
            table.setUpdatesEnabled(True)

    def _write_prices(self, table, compact: bool) -> None:
        """Write the two price cells of every row, long or short."""
        self._compact = compact
        last = table.columnCount() - 1
        for index, row in enumerate(self.shown_rows):
            for column, at_max in ((last - 1, False), (last, True)):
                item = table.item(index, column)
                if item is not None:
                    cells.fill_price(item, row, at_max, self.cfg, compact)

    def _unique_at(self, index: int) -> str | None:
        if 0 <= index < len(self.shown_rows):
            return self.shown_rows[index].unique_name
        return None

    # -- writing and new prices --------------------------------------------
    def correct_dialog(self, unique_name: str) -> CorrectDialog:
        dialog = CorrectDialog(self.conn, self.cfg, unique_name, self)
        dialog.saved.connect(self._saved)
        return dialog

    def _correct_later(self, index: int) -> None:
        """Open the window of this row from the event loop, not from the
        table's own event: saving in it replaces the table, which Qt would
        then delete while still inside that event."""
        unique = self._unique_at(index)
        if unique is not None:
            QTimer.singleShot(0, self, lambda: self._correct(unique))

    def _correct(self, unique: str) -> None:
        if all(row.unique_name != unique for row in self.shown_rows):
            return
        dialog = self.correct_dialog(unique)
        dialog.exec()
        dialog.deleteLater()

    def _saved(self) -> None:
        self.holdings_changed.emit()
        self.refresh()

    def _price_fetched(self, unique_name: str) -> None:
        """Write the new prices of one row into its two cells. A page that is
        not shown reads everything again when it is opened."""
        if not self.isVisible() or self.table is None:
            return
        fresh = lists.one_row(self.conn, unique_name, self.cfg)
        if fresh is None or fresh.kind != self.kind:
            return
        for index, row in enumerate(self.rows):
            if row.unique_name == unique_name:
                self.rows[index] = fresh
                break
        for index, row in enumerate(self.shown_rows):
            if row.unique_name == unique_name:
                self.shown_rows[index] = fresh
                last = self.table.columnCount() - 1
                for column, at_max in ((last - 1, False), (last, True)):
                    cells.fill_price(self.table.item(index, column), fresh,
                                     at_max, self.cfg, self._compact)
                break
