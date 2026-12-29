"""What past imports wrote, and the way to take one back.

The inventory tables hold one number per thing: the latest. That answered "what
do I have" and nothing else — not "what did that import change", not "was that
number always wrong", and not "take it back". The one wrong number this tool
has produced, a stack of 12 stored as 2, was invisible for exactly that reason:
there was no 12 anywhere to compare against.

Rows are ordered by how far each moved. That is the order a mistake is found
in — a count that jumped by ten is worth a second look, one that moved by one
is the tool working.
"""
from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox, QFrame, QLabel, QMessageBox,
    QTableWidgetItem, QVBoxLayout,
)

from ui import theme
from ui.widgets.filter_chips import FieldRow
from ui.widgets.wrap_button import WrapButton
from ui.widgets.tables import fit_height, simple_table
from ui.widgets.messages import ask, plain
from ui.widgets.words import kind_word
from wft.data import db as dbq
from wft.ages import local_time
from wft.i18n import before_capitals, dated, shown, t, tn

#: Rows shown for one import. Enough to see the shape of what it did; the
#: journal keeps all of them either way.
ROW_LIMIT = 40

#: Imports offered in the picker. Deep enough to reach past a bad run and the
#: corrections after it - twelve was a fortnight of daily scanning and then a
#: cliff, with older imports neither visible nor reversible.
HISTORY_DEPTH = 50


class ImportHistory(QFrame):
    """A picker for past imports, what each changed, and an undo."""

    changed = Signal()

    def __init__(self, connection, parent=None, names=None):
        super().__init__(parent)
        self.conn = connection
        #: Gives the `db.GameNames` to show the rows with.
        self.names = names or (lambda: dbq.GameNames(connection))
        self.setObjectName("Card")
        self._build_ui()
        self.refresh()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(*theme.card_margins())
        layout.setSpacing(theme.px(0.7))

        heading = QLabel(before_capitals(t("What past imports wrote")))
        heading.setObjectName("SectionHeader")
        # Wraps only in a card too narrow for it (`resizeEvent`): a wrapping
        # label asks for two lines before it has a width, and the card would
        # keep that room.
        heading.setMinimumWidth(1)
        self.heading, self._heading_width = heading, 0
        layout.addWidget(heading)

        self.picker = QComboBox()
        self.picker.currentIndexChanged.connect(self._show_selected)
        # May be narrower than its longest entry: its minimum was that entry's
        # whole text (754px at 20pt) and the Import page ran sideways in a
        # 1600x900 window. The entries are full in the open list.
        self.picker.setSizeAdjustPolicy(
            QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.picker.setMinimumContentsLength(16)
        self.undo_button = WrapButton(t("Take this import back"))
        self.undo_button.clicked.connect(self._undo)
        layout.addWidget(FieldRow(self.picker, self.undo_button,
                                  least=theme.px(18)))

        self.note = QLabel("")
        self.note.setWordWrap(True)
        self.note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(self.note)

        # The shared table, fitted to the rows it holds: the page it
        # sits on scrolls. It used to be given "room for the header and a
        # handful of rows" as a pixel minimum, because given only what was
        # left over it showed the header and no row.
        self.table = simple_table(
            ["", t("Name"), t("Read as"), t("Was"), t("Now"), t("Change")], 0,
            stretch=1,
            wrap=True)
        layout.addWidget(self.table)

    def resizeEvent(self, event):  # noqa: N802 - Qt override
        super().resizeEvent(event)
        if not self.heading.wordWrap():
            self._heading_width = self.heading.sizeHint().width()
        margins = self.layout().contentsMargins()
        self.heading.setWordWrap(
            self.width() - margins.left() - margins.right() < self._heading_width)

    def refresh(self):
        self.picker.blockSignals(True)
        self.picker.clear()
        self._imports = dbq.recent_imports(self.conn, HISTORY_DEPTH)
        for entry in self._imports:
            label = t("#{id}  ·  {time}  ·  {changed} change(s) of {rows}",
                      id=entry["id"],
                      time=dated(local_time(entry["written_at"]), time=True),
                      changed=entry["changed"], rows=entry["rows"])
            if entry["undone_at"]:
                label += "   " + t("(taken back)")
            self.picker.addItem(label, entry["id"])
        self.picker.blockSignals(False)
        self.setVisible(bool(self._imports))
        if self._imports:
            self._show_selected()

    def _current(self):
        index = self.picker.currentIndex()
        if 0 <= index < len(self._imports):
            return self._imports[index]
        return None

    def _show_selected(self):
        entry = self._current()
        if entry is None:
            return
        undone = bool(entry["undone_at"])
        self.undo_button.setEnabled(not undone)
        source = entry["source"] or "—"
        # Mods and arcanes come from a file or a list, not from tiles.
        said = (t("From {source}.", source=source)
                if entry["kind"] == "upgrades" else
                t("{tiles} tile(s) read, {questions} needed review. From {source}.",
                  tiles=entry["tiles"] or "?",
                  questions=entry["questions"] or 0, source=source))
        self.note.setText(
            said
            + ("  " + t("Already taken back. The table still shows what the "
                        "import wrote.") if undone else ""))

        rows = dbq.import_rows(self.conn, entry["id"])[:ROW_LIMIT]
        game = self.names()
        self.table.setRowCount(len(rows))
        for index, row in enumerate(rows):
            before = row["before"] or 0
            after = row["after"] or 0
            self.table.setItem(index, 0, QTableWidgetItem(
                shown(kind_word(row["kind"]))))
            name = game(
                dbq.name_for(self.conn, row["kind"], row["unique_name"])
                if row["kind"] != "mastery"
                else dbq.name_for(self.conn, "item", row["unique_name"]))
            if row["rank"] is not None:
                name += f"  R{row['rank']}" if row["rank"] >= 0 else "  R?"
            self.table.setItem(index, 1, QTableWidgetItem(name))
            # What OCR read, beside what it was taken for. A number that turns
            # out wrong is always followed by "what did it think it saw", and
            # the answer used to be gone by then.
            reading = QTableWidgetItem(row["reading"] or "")
            reading.setForeground(theme.qcolor(theme.TEXT_DIM))
            self.table.setItem(index, 2, reading)
            self.table.setItem(index, 3, QTableWidgetItem(str(before)))
            self.table.setItem(index, 4, QTableWidgetItem(str(after)))
            delta = after - before
            cell = QTableWidgetItem("—" if not delta else f"{delta:+d}")
            # Only the size of the move is coloured, not its direction. A drop
            # is as often a correction as a loss, and calling one of them red
            # would be the tool having an opinion it has no basis for.
            if abs(delta) >= 5:
                cell.setForeground(theme.qcolor(theme.WARN))
            self.table.setItem(index, 5, cell)
        fit_height(self.table)

    def _undo(self):
        entry = self._current()
        if entry is None:
            return
        # Counted by the function that does the taking back, so the question
        # names the numbers the answer will have.
        left: dict = {}
        restored = dbq.undo_preview(self.conn, entry["id"], left)
        will = [tn("{n} row(s) will be put back as they were.",
                   "{n} row(s) will be put back as they were.", restored)]
        if left["changed"]:
            will.append(tn("{n} row(s) will be left alone: changed since this "
                           "import.",
                           "{n} row(s) will be left alone: changed since this "
                           "import.", left["changed"]))
        if left["already"]:
            will.append(tn("{n} row(s) already stand as before this import.",
                           "{n} row(s) already stand as before this import.",
                           left["already"]))
        if left["mastery"]:
            will.append(tn("{n} mastery mark(s) will be kept: another import "
                           "recorded them too.",
                           "{n} mastery mark(s) will be kept: another import "
                           "recorded them too.", left["mastery"]))
        if not ask(
                self, t("Take import back?"), "\n".join(will),
                t("Take import #{id} back?", id=entry["id"]), QMessageBox.No):
            return
        left = {}
        restored = dbq.undo_import(self.conn, entry["id"], left)
        said = [tn("{n} row(s) put back as they were.",
                   "{n} row(s) put back as they were.", restored)]
        if left["changed"]:
            said.append(tn("{n} row(s) left alone: changed since this import.",
                           "{n} row(s) left alone: changed since this import.",
                           left["changed"]))
        if left["already"]:
            said.append(tn("{n} row(s) already stood as before this import.",
                           "{n} row(s) already stood as before this import.",
                           left["already"]))
        if left["mastery"]:
            said.append(tn("{n} mastery mark(s) kept: another import recorded "
                           "them too.",
                           "{n} mastery mark(s) kept: another import recorded "
                           "them too.", left["mastery"]))
        QMessageBox.information(
            self, t("Import taken back"), plain("\n".join(said)))
        self.refresh()
        self.changed.emit()
