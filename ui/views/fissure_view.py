"""What can be opened right now, and which of it is worth opening.

Two halves of one question, and they were on different pages. The shelf knew
that twelve Lith O4 were the best thing to open; the game knew whether any Lith
fissure was running. Only the player held both, and only by alt-tabbing.

The openings table moved here from the plan page rather than being copied. That
page had grown six sections and was answering two different questions — what my
collection still needs, which is planning, and what to do in the next ten
minutes, which is playing. The sidebar already draws that line; this puts the
table on the right side of it.

Era chips filter both tables at once. That is the whole point of the page: pick
Lith and you see the Lith fissures that are open and the Lith relics worth
taking into them, or you see that there are none and pick something else.
"""
from __future__ import annotations

import time

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QScrollArea, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget,
)

from ui import theme
from ui.widgets.filter_chips import ALL, FilterChips
from ui.widgets.section import Section
from ui.widgets.tables import (
    Sort, fit_height, narrow, order_by, simple_table as _table, sortable,
)
from ui.workers.task import TaskWorker
from wft import net
from ui.widgets.empty_state import NO_DATA, no_game_data
from ui.widgets.words import mission_word
from wft.data import db as dbq
from wft.i18n import shown, t, Text, tn
from wft.world import fissures as fissures_mod

#: Eras in the order the game lists them. Omnia is deliberately absent: it is
#: not an era of relics, it is a fissure that accepts any of them.
ERA_ORDER = ("Lith", "Meso", "Neo", "Axi", "Requiem")

#: Above this many rows the openings table gets its own scrollbar. A shelf of
#: two hundred relics must not push the board off the screen. Rows rather than
#: the 360px this was: 360px is eight rows at 11pt and five at 20pt, and the
#: table is read by its rows.
OPENINGS_TABLE_ROWS = 8

#: How often the "ends in" column is recomputed. Only while the page is on
#: screen - a timer ticking behind a page nobody is looking at is a timer that
#: exists to spend battery.
TICK_MS = 60_000

#: How long an errored or empty board waits before being asked again. Their
#: edge answers from a two-minute cache, so asking faster than this cannot
#: produce a different answer - it can only spend one of their requests on
#: the same bytes.
RETRY_SECONDS = fissures_mod.CACHE_SECONDS


#: Fetches still in flight, held here rather than on the page.
#:
#: A QThread parented to a widget is destroyed with it, and destroying a
#: running QThread aborts the process - Qt says so and then calls abort().
#: Closing the application, or any test that builds this page and throws it
#: away, does exactly that while the request is still open. Held here, the
#: thread outlives the page it was started for; Qt drops the connections to a
#: deleted receiver on its own, so its answer simply goes nowhere.
_in_flight: set = set()


def wait_for_fetches(ms_each: int = 5000) -> bool:
    """Give a fetch still in flight `ms_each` to finish; whether all ended.

    Holding the workers in `_in_flight` saves them from dying with their page,
    but not from dying with the process: a QThread still running when Python
    tears down aborts just the same. The fetch starts on the page's first
    visit, so an application closed shortly after opening Fissures can reach
    exit with the request still open. Called from the quit path. Five seconds
    are enough for a board that is answering, and no upper limit for one that
    is not: the request has fifteen seconds for every step, and a second
    source is asked after the first. On False the caller has to leave without
    the teardown (`ui.app.leave`) - waiting it out here once ended a build of
    the release in an abort, with the first source slow to answer.
    """
    return all([worker.wait(ms_each) for worker in list(_in_flight)])


def _remaining(minutes: int) -> str:
    if minutes >= 60:
        return t("{hours} h {minutes}", hours=minutes // 60,
                 minutes=f"{minutes % 60:02d}")
    return t("{minutes} min", minutes=minutes)


class FissureView(QWidget):
    def __init__(self, cfg, parent=None):
        super().__init__(parent)
        #: The eras and boards chosen with the buttons, empty for all.
        self._eras: set = set()
        self._boards: set = set()
        self.cfg = cfg
        # What counts as quick is read from this config on every row.
        fissures_mod.use_config(cfg)
        self.conn = dbq.connect(cfg.db_path)
        dbq.assert_usable(self.conn)
        self.fissures: list = []
        self.error: str | None = None
        self._reason = None  # why the last request failed, translatable
        #: Whether the board has answered at all. Without it, an answer of
        #: "nothing is open" was displayed as "still loading" and the page sat
        #: there saying it forever.
        self.answered = False
        self._last_asked = 0.0
        self._worker = None
        self._board_rows: list = []
        #: None until the first refresh renders. The tick reads it, and the
        #: tick starts on show - a beat before `select` gets to refresh.
        self._board_table = None
        self._build_ui()

        self._tick = QTimer(self)
        self._tick.setInterval(TICK_MS)
        self._tick.timeout.connect(self._retime)
        # No refresh here: `MainWindow.select` refreshes the page on the way
        # in, which is also when the board is first worth asking for - a fetch
        # at construction spent a request on a page nobody had opened yet.

    # -- plumbing ---------------------------------------------------------
    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(*theme.page_margins())
        outer.setSpacing(theme.px(0.55))

        title = QLabel(t("Fissures"))
        title.setObjectName("ViewTitle")
        outer.addWidget(title)

        subtitle = QLabel(t(
            "What is open right now, and which relic on your shelf is worth "
            "taking into it."))
        subtitle.setObjectName("ViewSubtitle")
        subtitle.setWordWrap(True)
        outer.addWidget(subtitle)

        self.body = QVBoxLayout()
        self.body.setSpacing(theme.px(1.2))
        inner = QWidget()
        inner.setLayout(self.body)

        scroll = QScrollArea()
        scroll.setWidget(inner)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        outer.addWidget(scroll, 1)

    def _clear(self):
        """Take the old page apart, and take it apart *now*.

        `deleteLater` alone is not enough here, and this is the one page where
        that matters. Taking a widget out of a layout does not unparent it: it
        stays a child of the scroll area and stays painted where it was until
        the deferred delete runs. On every other page nothing rebuilds while
        somebody is looking, so nobody ever saw it.

        This page rebuilds when the board answers, a second or two after it is
        opened - under the player's hands. A click on "Neo" landed on a chip row
        that had already been replaced: the click reached `_apply_era`, which reads
        the *current* chips, found them saying "every era", and dutifully
        showed everything. The chip that was pressed stayed lit because it belonged
        to a widget nobody had told to go away yet.
        """
        while self.body.count():
            child = self.body.takeAt(0)
            widget = child.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

    def showEvent(self, event):  # noqa: N802 - Qt override
        super().showEvent(event)
        self._tick.start()

    def hideEvent(self, event):  # noqa: N802 - Qt override
        super().hideEvent(event)
        self._tick.stop()

    def refresh(self):
        """Rebuild the page, and ask the board for a fresh answer.

        The fetch is off the GUI thread and the page is built without waiting
        for it. Everything except the board is answerable from the database, so
        a slow or unreachable service must never be the reason this page is
        blank.
        """
        self._render()
        self._fetch()

    def _fetch(self, force: bool = False):
        if self._worker is not None and self._worker.isRunning():
            return
        self._last_asked = time.monotonic()
        def ask():
            try:
                return fissures_mod.active(self.cfg, force=force)
            except Exception as exc:
                # The worker's signal carries plain English; this keeps the
                # words the page can translate.
                self._reason = net.reason(exc)
                raise

        worker = TaskWorker(ask)
        _in_flight.add(worker)
        worker.finished.connect(lambda w=worker: _in_flight.discard(w))
        worker.finished_ok.connect(self._got_board)
        worker.failed.connect(self._board_failed)
        self._worker = worker
        worker.start()

    def _got_board(self, fissures):
        self.fissures, self.error, self.answered = list(fissures), None, True
        self._render()

    def _board_failed(self, message: str):
        error, reason = str(message), self._reason
        if reason:
            error = str(shown(reason))
        self.fissures, self.error, self.answered = [], error, True
        self._render()

    # -- rendering --------------------------------------------------------
    def _render(self):
        self._clear()
        self._era_chips = None
        self._board_chips = None
        self._board_rows = []
        self._board_table = None
        self._openings_table = None
        #: The "no match" lines, made after their tables are first filled.
        self._board_none = self._openings_none = None
        #: The order each table is in, kept on the page: the board is rebuilt
        #: every time the service answers, and an order living on the widget
        #: would be thrown away with it once a minute.
        self._order = {"board": {"column": 0, "descending": False},
                       "openings": {"column": 3, "descending": True}}
        self._openings_rows = []

        from wft.relic import openings as openings_mod

        ranked = [entry for entry in openings_mod.rank(self.conn)
                  if entry.expected > 0]

        # The chips come before either table because they belong to both. One
        # row of controls answering "which era am I playing" is the page.
        on_shelf = {entry.tier for entry in ranked} | self._eras
        on_board = {f.tier for f in self.fissures}
        eras = [tier for tier in ERA_ORDER if tier in on_shelf or tier in on_board]
        if eras:
            self._era_chips = FilterChips([(tier, tier) for tier in eras],
                                          all_label=t("Every era"))
            self._era_chips.choose(self._eras)
            self._era_chips.changed.connect(self._keep_eras)
            self.body.addWidget(self._era_chips)

        self._board_section()
        self._openings_section(ranked)
        self.body.addStretch(1)
        self._apply_era()

    def _board_section(self):
        section = Section(t("Open now"), "", theme.ACCENT)
        self.body.addWidget(section)
        layout = section.body

        if self.error:
            note = QLabel(t(
                "The fissure board could not be read: {error}\n\n"
                "It will be asked again in a couple of minutes. Everything "
                "else on this page comes from your own database and is "
                "unaffected.", error=self.error))
            note.setTextFormat(Qt.PlainText)  # it quotes the server
            note.setWordWrap(True)
            note.setStyleSheet(f"color: {theme.WARN};")
            layout.addWidget(note)
            section.toggle.setText(t("Open now — unavailable"))
            self._add_refresh(layout)
            return
        if not self.fissures:
            if not self.answered:
                self._faint(layout, t("Reading the board…"))
                section.toggle.setText(t("Open now"))
                return
            # An answer that contains nothing. Named rather than left looking
            # like a slow connection, because it is neither: the service has
            # been reached and it has nothing to say.
            self._faint(layout, t("No fissure is open right now."))
            section.toggle.setText(t("Open now — nothing current"))
            self._add_refresh(layout)
            return

        # The three lists the game shows separately. Kept apart because adding
        # them gives a number that matches nothing on screen: thirty-two
        # against the ten in front of the player.
        self._board_chips = FilterChips(
            [(kind, shown(fissures_mod.KIND_LABELS[kind]))
             for kind in fissures_mod.KINDS],
            all_label=t("All boards"))
        self._board_chips.choose(self._boards)
        self._board_chips.changed.connect(self._keep_boards)
        layout.addWidget(self._board_chips)

        rows = list(self.fissures)
        table = _table([t("Era"), t("Node"), t("Mission"), t("Board"), t("Ends in")],
                       len(rows), stretch=1, scroll_x=True)
        narrow(table, shrink=(1, 2), drop=(3,))
        # Era first, by the game's own order rather than the alphabet: Lith
        # before Axi is what the relic screen says, and A-to-Z would put Axi
        # at the top of a list nobody reads that way.
        columns = {
            0: Sort(lambda f: f.tier_num),
            1: Sort(lambda f: f.node.casefold()),
            2: Sort(lambda f: f.mission.casefold()),
            3: Sort(lambda f: shown(fissures_mod.KIND_LABELS[f.kind]).casefold()),
            # Soonest first, because a fissure is a thing that runs out.
            4: Sort(lambda f: f.expiry),
        }
        self._board_table = table
        self._board_rows = rows

        def fill():
            order_by(rows, columns, self._order["board"],
                     tiebreak=lambda f: f.expiry)
            for index, fissure in enumerate(rows):
                era = QTableWidgetItem(fissure.tier)
                if fissure.tier == fissures_mod.ANY_ERA:
                    era.setForeground(QColor(theme.GOOD))
                    era.setToolTip(t("Takes a relic of any era"))
                table.setItem(index, 0, era)
                table.setItem(index, 1, QTableWidgetItem(fissure.node))
                mission = QTableWidgetItem(mission_word(fissure.mission))
                if fissure.is_quick:
                    mission.setForeground(QColor(theme.GOOD))
                    mission.setToolTip(t("Short run — ten reactant and out"))
                table.setItem(index, 2, mission)
                board = QTableWidgetItem(
                    shown(fissures_mod.KIND_LABELS[fissure.kind]))
                if fissure.kind != "normal":
                    board.setForeground(QColor(theme.TEXT_DIM))
                table.setItem(index, 3, board)
                table.setItem(index, 4, QTableWidgetItem(
                    _remaining(fissure.minutes_left())))
            # The chips hide rows by index, so what is hidden has to be worked
            # out again every time the rows move.
            self._apply_era()

        fill()
        sortable(table, columns, self._order["board"], fill)
        layout.addWidget(table)
        self._board_none = self._no_match(
            layout, t("No open fissure matches the buttons above."))
        self._add_refresh(layout)

    def _add_refresh(self, layout):
        row = QHBoxLayout()
        button = QPushButton(t("Refresh the board"))
        button.setToolTip(t(
            "The service caches for two minutes, so asking faster than that "
            "returns the same answer."))
        button.clicked.connect(lambda: self._fetch(force=True))
        row.addWidget(button)
        row.addStretch(1)
        holder = QWidget()
        holder.setLayout(row)
        layout.addWidget(holder)

    def _faint(self, layout, text: str):
        label = QLabel(text)
        label.setStyleSheet(f"color: {theme.TEXT_FAINT};")
        label.setWordWrap(True)
        layout.addWidget(label)

    def _no_match(self, layout, text: str) -> QLabel:
        """The line under a table of which the chips hide every row."""
        label = QLabel(text)
        label.setStyleSheet(f"color: {theme.TEXT_FAINT};")
        label.setWordWrap(True)
        label.setVisible(False)
        layout.addWidget(label)
        return label

    def _openings_section(self, ranked):
        """Which relic to open next, and whether refining it is worth it.

        Moved here from the plan page unchanged. The one thing added is the
        shared era filter above it: the question "which of my Lith relics is
        worth opening" is only ever asked when a Lith fissure is open.
        """
        from wft.relic import openings as openings_mod

        section = Section(
            tn("Open next — {n} relic(s) can drop something you need",
               "Open next — {n} relic(s) can drop something you need",
               len(ranked)),
            t("Chance: how likely one opening gives you a part you still need. "
              "At Radiant: the same chance if the relic were refined to "
              "Radiant. Refining raises the chance of the rare part and lowers "
              "the common ones, so it helps only when what you need is the "
              "rare part."),
            theme.ACCENT)
        self.body.addWidget(section)
        self._openings_section_widget = section
        layout = section.body

        if not ranked:
            if no_game_data(self.conn):
                why = str(shown(NO_DATA))
            elif not dbq.owned_relics(self.conn):
                why = t("No relics are recorded yet. Record your relics on the "
                        "Import page, or add them under Collection → Add and "
                        "correct.")
            else:
                why = t("None of your relics drops a part you are missing.")
            self._faint(layout, why)
            return

        table = _table([t("Relic"), t("Held"), t("Refinement"), t("Chance"),
                        t("At Radiant"), t("What you want from it")],
                       len(ranked), stretch=5, wrap=True, scroll_x=True)
        # What you want is the reason for the row and only wraps; the
        # refinement goes, the chance beside it already counts it.
        narrow(table, shrink=(0, 5), drop=(2, 4))
        from ui.widgets.relic_detail import RARITY_WORDS

        game = dbq.game_names(self.cfg, self.conn)
        columns = {
            0: Sort(lambda e: game.key(e.name)),
            1: Sort(lambda e: e.held, descending_first=True),
            2: Sort(lambda e: game.refinement(e.refinement).casefold()),
            3: Sort(lambda e: e.expected, descending_first=True),
            4: Sort(lambda e: e.refined, descending_first=True),
            # The column reads as a list of parts, so it sorts as one: how
            # many of the six this relic drops are parts you still want.
            5: Sort(lambda e: len(e.wanted), descending_first=True),
        }
        self._openings_table = table
        self._openings_rows = ranked

        def fill():
            # The page's own answer to "what next": the best opening first,
            # vaulted ahead of farmable and the deeper stack ahead of the
            # single copy where two are worth the same.
            order_by(ranked, columns, self._order["openings"],
                     tiebreak=lambda e: (not e.vaulted, -e.held, game.key(e.name)))
            for index, entry in enumerate(ranked):
                name = QTableWidgetItem(game(entry.name))
                if entry.vaulted:
                    name.setForeground(QColor(theme.VAULTED))
                    name.setToolTip(t("Vaulted — no more of these will drop"))
                table.setItem(index, 0, name)
                table.setItem(index, 1, QTableWidgetItem(f"x{entry.held}"))
                table.setItem(index, 2, QTableWidgetItem(
                    game.refinement(entry.refinement)))

                per = QTableWidgetItem(openings_mod.percent(entry.expected))
                per.setForeground(QColor(theme.GOOD if entry.expected >= 0.5
                                         else theme.TEXT))
                per.setToolTip(t("How likely one opening gives a part you "
                                 "still need."))
                table.setItem(index, 3, per)

                # The same chance if the relic were Radiant: green when
                # refining raises it, dim when it does not. Refining trades
                # commons for rares, so a relic wanted for its commons gets
                # worse and one wanted for its rare gets better.
                refined = QTableWidgetItem(openings_mod.percent(entry.refined))
                refined.setForeground(QColor(
                    theme.GOOD if entry.refined > entry.expected + 1e-9
                    else theme.TEXT_DIM))
                tip = t("The chance of a part you still need if this relic "
                        "were refined to Radiant.")
                rare = next((w for w in entry.wanted if w[1] == "RARE"), None)
                if rare and entry.refinement.upper() != "RADIANT":
                    after = dbq.DROP_CHANCE["RADIANT"]["RARE"]
                    tip += "\n\n" + t(
                        "The rare part you want goes from {now} to {after}.",
                        now=f"{rare[2]:.0%}", after=f"{after:.0%}")
                refined.setToolTip(tip)
                table.setItem(index, 4, refined)

                wanted = ", ".join(
                    f"{game(part)} ({shown(RARITY_WORDS.get(rarity, rarity))[:1]}{chance:.0%})"
                    for part, rarity, chance in entry.wanted[:3])
                if len(entry.wanted) > 3:
                    wanted += "  " + t("+{count} more",
                                      count=len(entry.wanted) - 3)
                cell = QTableWidgetItem(wanted)
                cell.setToolTip(t("The letter and the number after a part: how "
                                  "rare it is in this relic, and the chance to "
                                  "get it from one opening.") + "\n" + ", ".join(
                    f"{str(shown(word))[:1]} = {shown(word)}"
                    for word in RARITY_WORDS.values()))
                table.setItem(index, 5, cell)
            self._apply_era()

        fill()
        sortable(table, columns, self._order["openings"], fill)

        table.setSelectionMode(QTableWidget.SingleSelection)
        table.setToolTip(t("Click a relic to see everything it drops"))
        table.cellClicked.connect(
            lambda row, _column: self._open_relic(ranked[row].name))
        layout.addWidget(table)
        self._openings_none = self._no_match(
            layout, t("No relic of yours is of the era you picked."))
        # `simple_table` has already sized itself to its rows; this only caps
        # it, and the table keeps the cap when its wrapped rows change height.
        # Asking for `resizeRowsToContents` here instead blew the first row
        # up to the full height of the table - the stretch column has no width
        # yet at this point, so the text it measures is one very tall line.
        fit_height(table, max_rows=OPENINGS_TABLE_ROWS)

    def _open_relic(self, relic_name: str) -> None:
        from ui.widgets.relic_detail import RelicDetail

        RelicDetail(self.conn, relic_name, self,
                    names=dbq.game_names(self.cfg, self.conn)).exec()

    # -- filtering --------------------------------------------------------
    def _keep_eras(self, chosen: set) -> None:
        """The buttons are built anew with every answer; the choice stays."""
        self._eras = chosen - {ALL}
        self._apply_era()

    def _keep_boards(self, chosen: set) -> None:
        self._boards = chosen - {ALL}
        self._apply_era()

    def _apply_era(self, *_args):
        """One filter, both tables.

        Omnia rows survive every era filter, because an Omnia fissure takes
        whatever relic you bring. Hiding it under "Lith" would remove the one
        door that is open to a Lith relic when no Lith fissure is running.
        """
        eras = self._era_chips.active() if self._era_chips else {ALL}
        boards = self._board_chips.active() if self._board_chips else {ALL}

        shown_board = 0
        if self._board_table is not None:
            for row, fissure in enumerate(self._board_rows):
                keep = ((eras == {ALL} or fissure.tier in eras
                         or fissure.tier == fissures_mod.ANY_ERA)
                        and (boards == {ALL} or fissure.kind in boards))
                self._board_table.setRowHidden(row, not keep)
                shown_board += keep
            if self._board_none is not None:
                self._board_none.setVisible(not shown_board)
            section = self._board_table.parent()
            while section is not None and not isinstance(section, Section):
                section = section.parent()
            if section is not None:
                section.toggle.setText(tn("Open now — {n} fissure(s)",
                                          "Open now — {n} fissure(s)",
                                          shown_board))

        if self._openings_table is not None:
            shown = 0
            for row, entry in enumerate(self._openings_rows):
                keep = eras == {ALL} or entry.tier in eras
                self._openings_table.setRowHidden(row, not keep)
                shown += keep
            fit_height(self._openings_table, max_rows=OPENINGS_TABLE_ROWS)
            if self._openings_none is not None:
                self._openings_none.setVisible(not shown)
            total = len(self._openings_rows)
            self._openings_section_widget.toggle.setText(
                tn("Open next — {shown} of {n} relic(s) can drop something "
                   "you need",
                   "Open next — {shown} of {n} relic(s) can drop something "
                   "you need", total, shown=shown)
                if shown != total else
                tn("Open next — {n} relic(s) can drop something you need",
                   "Open next — {n} relic(s) can drop something you need",
                   total))

    def _retime(self):
        """Recompute the countdown without asking the service again.

        The expiry is already known; only the clock moved. Refetching once a
        minute for a number this page can work out itself would be a request
        an hour for nothing.
        """
        if self._board_table is None:
            # No board on screen: the fetch errored, or it answered with
            # nothing. Neither state heals by being looked at - warframestat's
            # poller falling hours behind is a thing that has really happened,
            # and the page used to sit in its error note until somebody
            # pressed the button. Ask again on the service's own cache
            # cadence; `answered` keeps the very first fetch from doubling.
            if (self.answered
                    and time.monotonic() - self._last_asked >= RETRY_SECONDS):
                self._fetch()
            return
        expired = False
        for row, fissure in enumerate(self._board_rows):
            left = fissure.minutes_left()
            expired = expired or left <= 0
            item = self._board_table.item(row, 4)
            if item is not None:
                item.setText(_remaining(left))
        if expired:
            # One has ended, so the board on screen is now wrong about more
            # than the clock. Ask - the cache decides whether that costs a
            # request.
            self._fetch()
