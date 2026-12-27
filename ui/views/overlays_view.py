"""Overlays: grids the tool draws over the game window.

Two cards. The reward overlay draws the recommendation over the reward
screen: a switch, a test button that shows the last reading again, a status
line. The palette grid: a labelled 5 x 18 grid over the colour palette in
the Arsenal, so a cell can be named ("B7") instead of counted. The grid is
drawn by a helper process (`ui.overlay`); this page starts and stops it, shows
what it reports and stores the position the user locked it at.
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QBoxLayout, QColorDialog, QComboBox, QFrame, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QMessageBox, QPushButton, QScrollArea, QSpinBox, QVBoxLayout,
    QWidget,
)

from ui import geometry, settings_io, theme
from ui.overlay import drawing, looks
from ui.widgets.filter_chips import FlowRow
from ui.widgets.messages import plain
from ui.widgets.overlay_preview import OverlayPreview
from ui.widgets.wrap_button import WrapButton
from ui.widgets.wrap_check import WrapCheckBox
from wft import net
from wft.i18n import N_, msg, shown, t

ALIGN_HELP = N_(
    "While aligning: drag the grid with the left mouse button. Drag the yellow "
    "square at the bottom right, or hold Shift while dragging, to change its "
    "size. The arrow keys move it by 1 pixel, with Shift they change the size; "
    "hold Ctrl for 10 pixels. Enter or a double click locks it where it is, "
    "Esc takes back what you changed.")


#: The fields of "Custom colours": part of the look, label.
PARTS = (
    ("frame", N_("Frame of the card to take")),
    ("take", N_("TAKE THIS")),
    ("best", N_("Best value of a line")),
    ("lines", N_("Other lines")),
    ("box", N_("Background of the lines")),
    ("tick", N_("Tick on your pick")),
)

#: The words for the codes of `looks.warnings`.
WARNINGS = {
    "light": N_("Hard to read on a light picture."),
    "box": N_("Hard to read on the background of the lines."),
    "plain": N_("Close to the colour of the other lines: the best value will not "
                "stand out."),
    "page": N_("Hard to read on the cards of the Rewards page."),
}


def _clear_ground(widget: QWidget) -> None:
    """No ground of its own for a plain container inside a card, or it shows as
    a patch in the window's colour; the widgets in it keep theirs."""
    widget.setObjectName("PlainBox")
    widget.setStyleSheet("#PlainBox { background: transparent; }")


class _Fields(QWidget):
    """The fields of "Custom colours": label, field, swatch and button in one
    line each; where that is too wide, the label above the field and the button
    under it."""

    def __init__(self, parent=None):
        super().__init__(parent)
        _clear_ground(self)
        self.grid = QGridLayout(self)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setVerticalSpacing(theme.px(0.5))
        self.grid.setHorizontalSpacing(theme.px(0.8))
        #: (label, field, swatch, button, hint) per part, and the button for all.
        self.rows: list = []
        self.every: QPushButton | None = None
        self._narrow: bool | None = None

    def place(self, narrow: bool) -> None:
        if narrow == self._narrow:
            return
        self._narrow = narrow
        grid = self.grid
        for widgets in (*self.rows, (self.every,)):
            for widget in widgets:
                grid.removeWidget(widget)
        lines = 3 if narrow else 2
        for number, (label, edit, swatch, back, hint) in enumerate(self.rows):
            line = lines * number
            label.setWordWrap(narrow or label.property("wraps") is True)
            if narrow:
                grid.addWidget(label, line, 0, 1, 5)
                grid.addWidget(edit, line + 1, 0)
                grid.addWidget(swatch, line + 1, 1)
                grid.addWidget(back, line + 2, 0, 1, 5)
                grid.addWidget(hint, line + 1, 2, 1, 3)
            else:
                grid.addWidget(label, line, 0)
                grid.addWidget(edit, line, 1)
                grid.addWidget(swatch, line, 2)
                grid.addWidget(back, line, 3, Qt.AlignLeft)
                grid.addWidget(hint, line + 1, 0, 1, 4)
        grid.addWidget(self.every, lines * len(self.rows), 0, 1,
                       5 if narrow else 4, Qt.Alignment() if narrow else Qt.AlignLeft)
        grid.setColumnStretch(4, 1)
        self.updateGeometry()

    def _line_width(self) -> int:
        """The width of the one-line form."""
        if not self.rows:
            return 0
        gap = self.grid.horizontalSpacing()
        labels = max((row[0].minimumSizeHint().width()
                      if row[0].property("wraps") else
                      row[0].fontMetrics().horizontalAdvance(row[0].text()))
                     for row in self.rows)
        _label, edit, swatch, back, _hint = self.rows[0]
        return max(labels + edit.width() + swatch.width()
                   + back.sizeHint().width() + 3 * gap,
                   self.every.sizeHint().width())

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        # Always that of one line, or `_Beside` would keep the narrow form.
        return QSize(self._line_width(), super().sizeHint().height())

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        if not self.rows:
            return super().minimumSizeHint()
        _label, edit, swatch, back, _hint = self.rows[0]
        width = max(edit.width() + self.grid.horizontalSpacing() + swatch.width(),
                    back.minimumSizeHint().width(),
                    self.every.minimumSizeHint().width())
        return QSize(width, super().minimumSizeHint().height())

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self.place(self.width() < self._line_width())


class _Beside(QWidget):
    """Two widgets side by side where there is room for both, else one under
    the other."""

    def __init__(self, first: QWidget, second: QWidget, parent=None):
        super().__init__(parent)
        _clear_ground(self)
        self.first, self.second = first, second
        self.box = QBoxLayout(QBoxLayout.TopToBottom, self)
        self.box.setContentsMargins(0, 0, 0, 0)
        self.box.setSpacing(theme.px(1.2))
        self.box.addWidget(first)
        self.box.addWidget(second)

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        # The width of the stacked form, or it could never get narrow enough to
        # stack.
        size = super().minimumSizeHint()
        size.setWidth(max(self.first.minimumSizeHint().width(),
                          self.second.minimumWidth()))
        return size

    def arrange(self) -> None:
        beside = (not self.first.isHidden()
                  and self.width() >= self.first.sizeHint().width() + theme.px(36))
        wanted = QBoxLayout.LeftToRight if beside else QBoxLayout.TopToBottom
        if self.box.direction() != wanted:
            self.box.setDirection(wanted)
        self.box.setAlignment(self.first, Qt.AlignTop if beside else Qt.Alignment())
        self.box.setAlignment(self.second, Qt.AlignTop if beside else Qt.Alignment())
        self.box.setStretch(1, 1 if beside else 0)

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self.arrange()


def _swatch(colours: dict) -> QIcon:
    """A small icon of a preset: the frame colour with the text colour inside."""
    pixmap = QPixmap(28, 16)
    pixmap.fill(QColor(colours["frame"]))
    painter = QPainter(pixmap)
    painter.fillRect(5, 4, 18, 8, QColor(colours["best"]))
    painter.end()
    return QIcon(pixmap)


def describe(state: dict | None, running: bool) -> str:
    """The status line for the last `state` message of the helper."""
    if not running or not state or not state.get("shown"):
        return msg("Not running") if not running else msg("Not shown")
    position = state.get("position") or {}
    where = (f"x {position.get('x')}, y {position.get('y')}, "
             f"{position.get('w')} × {position.get('h')}")
    if state.get("mode") == "aligning":
        return msg("Aligning at {where}", where=where)
    return msg("Shown, locked at {where}", where=where)


class OverlaysView(QWidget):
    def __init__(self, cfg, client, parent=None, rewards=None):
        super().__init__(parent)
        self.cfg = cfg
        self.client = client
        #: The reward overlay (`ui.overlay.rewards.RewardOverlay`); without one
        #: the page shows the palette grid only.
        self.rewards = rewards
        self._state: dict | None = None
        self._build_ui()
        if rewards is not None:
            rewards.shown.connect(lambda _token: self._reward_status(t("Shown over the game.")))
            rewards.ended.connect(self._reward_ended)
            rewards.unavailable.connect(self._reward_unavailable)
        client.state.connect(self._on_state)
        client.failed.connect(self._on_failed)
        client.stopped.connect(self._on_stopped)
        self._update_controls()

    def refresh(self) -> None:
        self._update_controls()
        if self.rewards is not None:
            self._update_test_button()

    # -- layout --------------------------------------------------------------
    def _build_ui(self) -> None:
        outer = QVBoxLayout(self)
        outer.setContentsMargins(*theme.page_margins())
        outer.setSpacing(theme.px(0.4))

        title = QLabel(t("Overlays"))
        title.setObjectName("ViewTitle")
        subtitle = QLabel(t(
            "Drawings over the game window. Mouse clicks go through them to "
            "the game, and nothing is sent to it. While the reward overlay is "
            "up, the tool looks at the heading of the reward screen to know "
            "when to take it away, and at your left clicks if it counts your "
            "pick."))
        subtitle.setObjectName("ViewSubtitle")
        subtitle.setWordWrap(True)
        outer.addWidget(title)
        outer.addWidget(subtitle)
        outer.addSpacing(theme.px(0.8))

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        outer.addWidget(scroll, 1)
        body = QWidget()
        scroll.setWidget(body)
        layout = QVBoxLayout(body)
        layout.setSpacing(theme.px(1.2))
        layout.setContentsMargins(0, 0, theme.px(0.8), 0)
        if self.rewards is not None:
            layout.addWidget(self._reward_group())
        layout.addWidget(self._palette_group())
        layout.addStretch(1)

    def _reward_group(self) -> QGroupBox:
        group = QGroupBox(t("Reward overlay"))
        grid = QGridLayout(group)
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setHorizontalSpacing(theme.px(0.8))
        row = 0

        what = QLabel(t("After you press the hotkey on the reward screen, the "
                        "recommendation is drawn over the game itself: a frame "
                        "and TAKE THIS on the card to take, and a few lines "
                        "under the player names of every card (platinum price, "
                        "ducats, mastery, what is missing) on a background of their own. Click the card you take in the game and a tick "
                        "shows on it. It goes away with the reward screen, after 15 "
                        "seconds at the latest. While it is shown, the desktop "
                        "notification is not sent. The Rewards page stays as it "
                        "is. The preview in this card shows the overlay in the "
                        "chosen colours."))
        what.setWordWrap(True)
        grid.addWidget(what, row, 0, 1, 4)
        row += 1

        self.rewards_box = WrapCheckBox(t("Show the recommendation over the game"))
        self.rewards_box.setChecked(bool(self.cfg.get("overlay.rewards", True)))
        self.rewards_box.toggled.connect(self._rewards_toggled)
        grid.addWidget(self.rewards_box, row, 0, 1, 4)
        row += 1

        self.click_box = WrapCheckBox(t("Count the card I click as my pick"))
        self.click_box.setToolTip(t(
            "While the overlay is up, left clicks in the game are read to see "
            "which card you click. A tick shows on it, the last card you click "
            "counts, and it is recorded when the overlay goes away (undo on the "
            "Rewards page). Nothing is sent to the game and nothing is stored "
            "but the card."))
        self.click_box.setChecked(bool(self.cfg.get("overlay.click_to_pick", True)))
        self.click_box.setEnabled(self.rewards_box.isChecked())
        self.click_box.toggled.connect(self._click_toggled)
        grid.addWidget(self.click_box, row, 0, 1, 4)
        row += 1

        self.own_box = WrapCheckBox(t(
            "Count your own card (the leftmost) when you click none"))
        self.own_box.setToolTip(t(
            "If the reward screen closes and you clicked no card, you get the "
            "reward of your own relic, the leftmost card, and it is recorded "
            "(undo on the Rewards page). Switch this off if you choose with the "
            "keyboard or a controller: the tool sees no click then."))
        self.own_box.setChecked(
            self.cfg.get("overlay.own_card_when_unclicked", True) is True)
        self._sync_own_box()
        self.own_box.toggled.connect(self._own_toggled)
        grid.addWidget(self.own_box, row, 0, 1, 4)
        row += 1

        grid.addWidget(QLabel(t("Colours")), row, 0)
        self.colours_box = QComboBox()
        # May be narrower than its longest entry, which is full in the list.
        self.colours_box.setSizeAdjustPolicy(
            QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.colours_box.setMinimumContentsLength(8)
        self.colours_box.addItem(_swatch(looks.FIXED["red-green"]), t("Red frame, green text"), "red-green")  # i18n: the key
        self.colours_box.addItem(_swatch(looks.FIXED["blue-orange"]),
                                 t("Orange frame, blue text (colour-blind safe)"),
                                 "blue-orange")  # i18n: the key
        for name, colours in looks.theme_presets().items():
            self.colours_box.addItem(
                _swatch(colours),
                t("Theme {name}", name=theme.LABELS.get(name, name)), name)
        self.colours_box.addItem(t("Custom colours"), looks.CUSTOM)
        self.colours_box.setToolTip(t(
            "The colours of the overlay, as the preview shows them. With Custom "
            "colours every part has a field of its own. Applies the next time "
            "the overlay is drawn. The colour for the best value of a line is "
            "also used on the Rewards page."))
        wanted = self.cfg.get("overlay.colours")
        self.colours_box.setCurrentIndex(max(0, self.colours_box.findData(wanted)))
        self.colours_box.currentIndexChanged.connect(self._colours_changed)
        grid.addWidget(self.colours_box, row, 1, 1, 3)
        row += 1

        # For a preset there is no field to put the warning under.
        self.page_hint = QLabel("")
        self.page_hint.setWordWrap(True)
        self.page_hint.setStyleSheet(f"color: {theme.WARN};")
        grid.addWidget(self.page_hint, row, 1, 1, 3)
        row += 1

        self.custom_edits: dict[str, QLineEdit] = {}
        self.custom_swatches: dict[str, QPushButton] = {}
        self.custom_hints: dict[str, QLabel] = {}
        self.custom_labels: list[QLabel] = []
        self.custom_back: dict[str, QPushButton] = {}
        self.custom_fields = fields = _Fields()
        saved = looks.custom_from_config(self.cfg)
        for key, title in PARTS:
            label = QLabel(shown(title))
            self.custom_labels.append(label)
            edit = QLineEdit(saved[key])
            edit.setMaxLength(7)
            edit.setFixedWidth(theme.px(8))
            if key == "best":
                edit.setToolTip(t("Also the colour of the best values on the "
                                  "Rewards page."))
                label.setText(t("Best value of a line (also on the Rewards page)"))
                label.setWordWrap(True)
                label.setProperty("wraps", True)
            edit.editingFinished.connect(lambda k=key: self._custom_edited(k))
            # A whole colour typed shows at once, without leaving the field.
            edit.textEdited.connect(
                lambda text, k=key: looks.valid_hex(text) and self._custom_edited(k))
            button = QPushButton("")
            button.setFixedWidth(theme.px(3))
            button.setToolTip(t("Pick the colour in a dialog"))
            button.clicked.connect(lambda _checked=False, k=key: self._custom_pick(k))
            back = WrapButton(t("Back to the theme's colour"))
            back.clicked.connect(
                lambda _checked=False, k=key: self._theme_colours((k,)))
            self.custom_back[key] = back
            hint = QLabel("")
            hint.setWordWrap(True)
            fields.rows.append((label, edit, button, back, hint))
            self.custom_edits[key], self.custom_swatches[key] = edit, button
            self.custom_hints[key] = hint
        every = WrapButton(t("All back to the theme's colours"))
        every.clicked.connect(
            lambda _checked=False: self._theme_colours(tuple(self.custom_edits)))
        fields.every = every
        fields.place(False)
        self.custom_back["all"] = every

        shown_look = QWidget()
        _clear_ground(shown_look)
        column = QVBoxLayout(shown_look)
        column.setContentsMargins(0, 0, 0, 0)
        self.preview = OverlayPreview(looks.look_from_config(self.cfg))
        caption = QLabel(t("Preview with made-up cards, on a bright picture (left) "
                           "and a dark one (right)."))
        caption.setWordWrap(True)
        caption.setStyleSheet(f"color: {theme.TEXT_DIM};")
        column.addWidget(caption)
        column.addWidget(self.preview)
        shown_look.setMinimumWidth(self.preview.minimumWidth())
        shown_look.setMaximumWidth(self.preview.maximumWidth())
        self.colour_area = _Beside(self.custom_fields, shown_look)
        grid.addWidget(self.colour_area, row, 0, 1, 4)
        row += 1
        self._notes()
        self._sync_custom()

        self.reward_status = QLabel("")
        self.reward_status.setWordWrap(True)
        self.reward_status.setStyleSheet(theme.text("body", theme.TEXT))
        grid.addWidget(self.reward_status, row, 0, 1, 4)
        row += 1

        self.reward_error = QLabel("")
        self.reward_error.setWordWrap(True)
        self.reward_error.setStyleSheet(f"color: {theme.BAD};")
        self.reward_error.setVisible(False)
        grid.addWidget(self.reward_error, row, 0, 1, 4)
        row += 1

        buttons = QHBoxLayout()
        self.test_btn = WrapButton(t("Show over the last reward screen"))
        self.test_btn.setToolTip(t("Draws the last reading over the game window "
                                   "for 5 seconds, without checking that the "
                                   "reward screen is still up"))
        self.test_btn.clicked.connect(self._test_overlay)
        buttons.addWidget(self.test_btn)
        buttons.addStretch(1)
        grid.addLayout(buttons, row, 0, 1, 4)
        row += 1

        self.test_reason = QLabel("")
        self.test_reason.setWordWrap(True)
        self.test_reason.setStyleSheet(f"color: {theme.TEXT_DIM};")
        grid.addWidget(self.test_reason, row, 0, 1, 4)
        grid.setColumnStretch(3, 1)
        self._update_test_button()
        return group

    def _palette_group(self) -> QGroupBox:
        group = QGroupBox(t("Palette grid"))
        grid = QGridLayout(group)
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setHorizontalSpacing(theme.px(0.5))
        row = 0

        what = QLabel(t("Lays a grid with the letters A to E and the numbers 1 to "
                        "18 over the colour palette in the Arsenal, so you can "
                        "name a cell (for example B7) instead of counting. Put "
                        "the palette on screen, press Start, then align the grid "
                        "once; it stays where you lock it."))
        what.setWordWrap(True)
        grid.addWidget(what, row, 0, 1, 4)
        row += 1

        self.status = QLabel("")
        self.status.setWordWrap(True)
        self.status.setStyleSheet(theme.text("body", theme.TEXT))
        grid.addWidget(self.status, row, 0, 1, 4)
        row += 1

        self.error = QLabel("")
        self.error.setWordWrap(True)
        self.error.setStyleSheet(f"color: {theme.BAD};")
        self.error.setVisible(False)
        grid.addWidget(self.error, row, 0, 1, 4)
        row += 1

        buttons = FlowRow()
        self.start_btn = WrapButton(t("Start"))
        self.start_btn.setObjectName("Primary")
        self.start_btn.clicked.connect(self._start)
        self.stop_btn = WrapButton(t("Stop"))
        self.stop_btn.clicked.connect(self._stop)
        self.unlock_btn = WrapButton(t("Unlock"))
        self.unlock_btn.setToolTip(t("Align the grid again"))
        self.unlock_btn.clicked.connect(lambda: self.client.send({"cmd": "palette_unlock"}))
        self.lock_btn = WrapButton(t("Lock"))
        self.lock_btn.setToolTip(
            t("Keep the grid where it is; clicks go through again"))
        self.lock_btn.clicked.connect(lambda: self.client.send({"cmd": "palette_lock"}))
        self.reset_btn = WrapButton(t("Reset position"))
        self.reset_btn.setToolTip(
            t("Forget the stored position and align the grid anew"))
        self.reset_btn.clicked.connect(self._reset)
        for button in (self.start_btn, self.stop_btn, self.unlock_btn,
                       self.lock_btn, self.reset_btn):
            buttons.add(button)
        grid.addWidget(buttons, row, 0, 1, 4)
        row += 1

        help_label = QLabel(shown(ALIGN_HELP))
        help_label.setWordWrap(True)
        help_label.setStyleSheet(f"color: {theme.TEXT_DIM};")
        grid.addWidget(help_label, row, 0, 1, 4)
        row += 1

        style = drawing.style_from_config(self.cfg)
        self.names_box = WrapCheckBox(t("Cell names"))
        self.names_box.setToolTip(t("Write each cell's name into the cell"))
        self.names_box.setChecked(style["cell_names"])
        self.names_box.toggled.connect(self._names_changed)
        grid.addWidget(self.names_box, row, 0, 1, 4)
        row += 1

        font_label = QLabel(t("Font size"))
        font_label.setWordWrap(True)
        grid.addWidget(font_label, row, 0)
        self.font_spin = QSpinBox()
        self.font_spin.setRange(6, 60)
        self.font_spin.setSuffix(t(" pt"))
        self.font_spin.setValue(style["font_pt"])
        self.font_spin.valueChanged.connect(self._font_changed)
        grid.addWidget(self.font_spin, row, 1)
        row += 1

        opacity_label = QLabel(t("Line opacity"))
        opacity_label.setWordWrap(True)
        grid.addWidget(opacity_label, row, 0)
        self.opacity_spin = QSpinBox()
        self.opacity_spin.setRange(5, 100)
        self.opacity_spin.setSuffix(" %")
        self.opacity_spin.setValue(int(round(style["line_opacity"] * 100)))
        self.opacity_spin.valueChanged.connect(self._opacity_changed)
        grid.addWidget(self.opacity_spin, row, 1)
        grid.setColumnStretch(3, 1)
        return group

    # -- buttons ----------------------------------------------------------------
    def _style(self) -> dict:
        return drawing.style_from_config(self.cfg)

    def _show_command(self, position: dict | None) -> dict:
        return {"cmd": "palette_show", "position": position, "style": self._style()}

    def _start(self) -> None:
        self._clear_error()
        self.client.send(self._show_command(geometry.palette_position()))
        self._update_controls()

    def _stop(self) -> None:
        self.client.stop()

    def _reset(self) -> None:
        self._clear_error()
        geometry.clear_palette()
        self.client.send(self._show_command(None))
        self._update_controls()

    # -- the reward overlay ------------------------------------------------------
    def _rewards_toggled(self, checked: bool) -> None:
        try:
            settings_io.save_value(self.cfg, "overlay", "rewards", bool(checked))
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        self.click_box.setEnabled(checked)
        self._sync_own_box()
        self._sync_custom()
        if not checked and self.rewards is not None:
            self.rewards.hide()

    def _colours_changed(self, _index: int) -> None:
        wanted = str(self.colours_box.currentData())
        in_use = looks.look_from_config(self.cfg)
        try:
            # The first time, "Custom colours" starts from the colours in use.
            # Colours the user saved before are theirs and stay.
            if wanted == looks.CUSTOM and not settings_io.lines_with_keys(
                    "overlay", looks.CUSTOM_KEYS):
                for key, colour in in_use.items():
                    settings_io.save_value(self.cfg, "overlay", f"custom_{key}", colour)
                    self.custom_edits[key].setText(colour)
            settings_io.save_value(self.cfg, "overlay", "colours", wanted)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        self._notes()
        self._sync_custom()

    def _sync_custom(self) -> None:
        """Show the custom fields only for "Custom colours"; all colour controls
        follow the switch for the overlay; the preview shows the look in use."""
        custom = self.colours_box.currentData() == looks.CUSTOM
        on = self.rewards_box.isChecked()
        self.colours_box.setEnabled(on)
        self.custom_fields.setVisible(custom)
        for widget in (*self.custom_labels, *self.custom_edits.values(),
                       *self.custom_swatches.values(),
                       *self.custom_back.values()):
            widget.setVisible(custom)
            widget.setEnabled(on)
        for hint in self.custom_hints.values():
            hint.setVisible(custom and bool(hint.text()))
        for key, edit in self.custom_edits.items():
            # While the field holds no colour, the one in use stays on show.
            colour = (looks.valid_hex(edit.text())
                      or looks.custom_from_config(self.cfg)[key])
            self.custom_swatches[key].setStyleSheet(
                f"background-color: {colour};")
        self.colour_area.arrange()
        look = looks.look_from_config(self.cfg)
        self.preview.set_look(look)
        unreadable = (not custom
                      and looks.warnings(look, theme.BG_CARD).get("best") == "page")
        self.page_hint.setText(t("Best values in this colour are hard to read on "
                                 "the cards of the Rewards page.")
                               if unreadable else "")
        self.page_hint.setVisible(unreadable)

    def _custom_edited(self, key: str) -> None:
        """Save a custom colour typed or picked; an invalid one is not saved."""
        edit = self.custom_edits[key]
        colour = looks.valid_hex(edit.text())
        if colour is None:
            hint = self.custom_hints[key]
            hint.setStyleSheet(f"color: {theme.BAD};")
            hint.setText(t("Use a colour like {example}.",
                           example=drawing.DEFAULT_LOOK[key]))
        else:
            if edit.text() != colour:
                edit.setText(colour)
            try:
                settings_io.save_value(self.cfg, "overlay", f"custom_{key}", colour)
            except OSError as exc:
                QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
            self._notes()
        self._sync_custom()

    def _theme_colours(self, keys) -> None:
        """Put the fields of `keys` back to the colours of the app's theme (the
        built-in ones where that theme reads badly on a light picture)."""
        preset = looks.theme_presets().get(theme.active(), drawing.DEFAULT_LOOK)
        for key in keys:
            self.custom_edits[key].setText(preset[key])
            self._custom_edited(key)

    def _notes(self) -> None:
        """Under each field, what is hard to see with the saved custom colours
        (they are saved all the same)."""
        found = looks.warnings(looks.custom_from_config(self.cfg), theme.BG_CARD)
        for key, hint in self.custom_hints.items():
            code = found.get(key)
            hint.setStyleSheet(f"color: {theme.WARN};")
            hint.setText(shown(WARNINGS[code]) if code else "")

    def _custom_pick(self, key: str) -> None:
        start = QColor(looks.valid_hex(self.custom_edits[key].text())
                       or drawing.DEFAULT_LOOK[key])
        picked = QColorDialog.getColor(start, self, shown(dict(PARTS)[key]))
        if picked.isValid():
            self.custom_edits[key].setText(picked.name())
            self._custom_edited(key)

    def _sync_own_box(self) -> None:
        """Grey while no click is read: without that nothing is known about
        what was clicked."""
        self.own_box.setEnabled(self.rewards_box.isChecked()
                                and self.click_box.isChecked())

    def _own_toggled(self, checked: bool) -> None:
        try:
            settings_io.save_value(self.cfg, "overlay", "own_card_when_unclicked",
                                   bool(checked))
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))

    def _click_toggled(self, checked: bool) -> None:
        self._sync_own_box()
        try:
            settings_io.save_value(self.cfg, "overlay", "click_to_pick", bool(checked))
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        if self.rewards is not None:
            self.rewards.refresh_arming()

    def _reward_status(self, text: str) -> None:
        self.reward_status.setText(text)
        self.reward_error.clear()
        self.reward_error.setVisible(False)

    def _reward_ended(self, reason: str) -> None:
        words = {"header": N_("The reward screen is gone."),
                 "time": N_("Time is up."), "hidden": N_("Hidden."),
                 "failed": N_("Stopped.")}
        if reason != "replaced":
            self.reward_status.setText(
                f"{t('Not shown.')} {shown(words.get(reason, ''))}")

    def _reward_unavailable(self, _token: int) -> None:
        self.reward_status.setText(t("Not shown."))
        self.reward_error.setText(
            shown(self.rewards.last_error) or t("The overlay could not be shown."))
        self.reward_error.setVisible(True)

    def _last_reading_args(self):
        """(arguments of the overlay, reason it cannot be had) for the last reading."""
        from ui.views.relic_panel import overlay_args
        from wft.relic import last_screen

        screen = last_screen.current()
        if screen is None or screen.result is None:
            return None, t("No reward screen has been read yet. Press the hotkey "
                           "on one first.")
        args = overlay_args(screen.result)
        if args is None:
            return None, t("The last reading found nothing to show.")
        return args, ""

    def _update_test_button(self) -> None:
        args, reason = self._last_reading_args()
        if args is not None and self.rewards.current_placement() is None:
            reason = t("The game window was not found.")
        self.test_btn.setEnabled(not reason)
        self.test_reason.setText(reason)
        self.test_reason.setVisible(bool(reason))

    def _test_overlay(self) -> None:
        from ui.overlay.rewards import TEST_SECONDS

        args, reason = self._last_reading_args()
        placement = self.rewards.current_placement() if args is not None else None
        if args is None or placement is None:
            self._update_test_button()
            return
        self.reward_status.setText(t("Showing for 5 seconds."))
        self.reward_error.setVisible(False)
        self.rewards.show(args, placement, None, None, seconds=TEST_SECONDS, test=True)

    # -- the look -------------------------------------------------------------------
    def _save_style(self, key: str, value) -> None:
        try:
            settings_io.save_value(self.cfg, "palette_grid", key, value)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        if self.client.running:
            self.client.send({"cmd": "palette_style", "style": self._style()})

    def _names_changed(self, checked: bool) -> None:
        self._save_style("cell_names", bool(checked))

    def _font_changed(self, value: int) -> None:
        self._save_style("font_pt", int(value))

    def _opacity_changed(self, percent: int) -> None:
        self._save_style("line_opacity", round(percent / 100, 2))

    # -- what the helper says ---------------------------------------------------------
    def _on_state(self, state: dict) -> None:
        self._state = state
        # The position is stored when the user locked it, and only then: a
        # state that merely repeats the stored one, or a cancelled alignment,
        # leaves the stored position alone.
        if (state.get("reason") == "lock" and state.get("mode") == "locked"
                and state.get("position")):
            try:
                geometry.save_palette(state["position"])
            except (KeyError, TypeError, ValueError) as exc:
                self._show_error(msg("The position could not be stored: {error}",
                                     error=str(exc)))
        self._update_controls()

    def _on_failed(self, message: str) -> None:
        self._show_error(message)
        self._update_controls()

    def _on_stopped(self) -> None:
        self._state = None
        self._update_controls()

    def _show_error(self, message: str) -> None:
        self.error.setText(shown(message))
        self.error.setVisible(True)

    def _clear_error(self) -> None:
        self.error.clear()
        self.error.setVisible(False)

    def _update_controls(self) -> None:
        running = bool(self.client.running)
        state = self._state if running else None
        mode = state.get("mode") if state and state.get("shown") else None
        self.status.setText(shown(describe(state, running)))
        self.start_btn.setEnabled(mode is None)
        self.stop_btn.setEnabled(running)
        self.unlock_btn.setEnabled(mode == "locked")
        self.lock_btn.setEnabled(mode == "aligning")
        self.reset_btn.setEnabled(mode is not None or geometry.stored_palette() is not None)
