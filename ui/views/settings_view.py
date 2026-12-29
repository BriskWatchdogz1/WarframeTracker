"""Settings: appearance, data freshness, the update job, hotkey, game window.

Six tabs, the same widget as the Collection page: Appearance, Game data,
Capture, Rewards, Fissures, Reset. The Rewards tab also holds the order
in which the recommendation weighs things.

Proves the GUI is wired to the real library first (D-order in the build
instructions): everything shown here comes from `wft.config` and the database
`meta` table, nothing is invented.
"""
from __future__ import annotations

import sys

from PySide6.QtCore import QObject, Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QAbstractSpinBox, QApplication, QCheckBox, QFileDialog, QSlider, QSpinBox,
    QComboBox, QFrame, QGridLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMessageBox, QPlainTextEdit, QPushButton,
    QScrollArea, QTabWidget, QVBoxLayout, QWidget,
)

from ui import settings_io, theme
from ui.widgets.elided_label import ElidedLabel
from ui.widgets.filter_chips import FlowRow
from ui.widgets.key_picker import KeyPicker
from ui.widgets.messages import plain
from ui.widgets.wide_combo import WideComboBox
from ui.widgets.wrap_check import WrapCheckBox
from ui.widgets.tables import widths_held
from ui.widgets.whole_tabs import WholeTabBar
from ui.widgets.words import holdings_phrase, mission_word
from ui.widgets.wrap_button import WrapButton
from wft import i18n, net, uilang
from wft.ages import age_phrase, local_time
from wft.i18n import N_, dated, error_text, grouped, join, msg, shown, t
from wft.data import build as build_mod, publicexport as pe, status as data_status
from wft import gamelang
from wft.data import db as dbq, localnames, reference as reference_mod
from wft.data import vaulted as vaulted_mod
from wft.profile import fetch as fetch_mod


def _run_update(cfg, *, force: bool = False, report=lambda _msg: None) -> dict:
    """The same sequence as `wf update`, reused rather than re-implemented.

    Runs on a worker thread (see ui/workers/task.py); every step reports a
    line of text so the Settings view can show real progress instead of a
    spinner with no information.

    Returns {"downloaded": manifests fetched, "counts": the build's counts};
    `UpdateJob` writes the first into the run log.
    """
    report(msg("config: {path}", path=cfg.source))
    index = pe.fetch_index(cfg)
    pending = pe.outdated(cfg, index)
    downloaded = 0
    if not pending and not force:
        report(msg("Manifests unchanged ({count} in index) — nothing to download.",
                   count=len(index)))
    else:
        targets = ([index[name] for name in cfg.get("sources.manifests", []) if name in index]
                   if force else pending)
        report(msg("Downloading {count} manifest(s)...", count=len(targets)))
        pe.download(cfg, targets, progress=lambda name, i, n: report(f"  [{i}/{n}] {name}"))
        downloaded = len(targets)

    # The names of a game that is not in English, by the same run. A failure
    # there leaves the English update to go through and is raised after it.
    language = gamelang.current(cfg).code
    local_error = None
    try:
        downloaded += localnames.refresh(cfg, language, force=force,
                                         report=report)
    except Exception as exc:  # noqa: BLE001 - raised again below
        local_error = exc
        report(msg("{language} NAMES NOT UPDATED: {error}",
                   language=gamelang.CAPITALS.get(language, language.upper()),
                   error=net.reason(exc)))

    notes: list[str] = []
    report(msg("Building database..."))
    counts = build_mod.build(cfg, notes)
    for key, value in counts.items():
        report(_count_line(build_mod.COUNT_NAMES, key, value))

    report(msg("Applying vault status from DE's drop tables..."))
    try:
        vault_counts = vaulted_mod.apply(cfg, notes)
    except vaulted_mod.DropTableError as exc:
        # The build above has already gone through; only the vault status is
        # stale, and it says so rather than pretending the update succeeded.
        for note in notes:
            report(msg("  note: {note}", note=note))
        report(msg("VAULT STATUS NOT UPDATED: {error}", error=error_text(exc)))
        raise
    for key, value in vault_counts.items():
        report(_count_line(vaulted_mod.COUNT_NAMES, key, value))
    for note in notes:
        report(msg("  note: {note}", note=note))
    if local_error is not None:
        raise local_error

    # The timestamp is written by the build itself, so that a `wf update` from
    # the shell and this button leave the same record behind.
    return {"downloaded": downloaded, "counts": counts}


def _count_line(names: dict, key: str, value):
    """One count of the build or the vault step, as the log box shows it."""
    return join("", ["  ", names.get(key, key), ": ",
                     grouped(value) if type(value) is int else str(value)])


class UpdateJob(QObject):
    """One download-and-build at a time, shared by every page that offers it.

    Settings ("Update now") and Setup ("Download game data") are two buttons for
    the one `_run_update`. Each starting its own worker would let both run at
    once, writing the same database and manifest files, and would leave each page
    blind to what the other started. One job object, owned by the application and
    handed to both: either page can start it, both show its log and both lock
    their buttons while it runs.

    The clock starts it too (`ui.workers.reference_update`), through the
    same `start`. Every run it starts is one `fetch_log` row of the job
    `reference`: written here, on the GUI thread, before the worker begins, and
    filled in when it ends. A log that cannot be written never stops the update.
    """

    progress = Signal(str)
    started = Signal()
    #: (succeeded, message). The message is the error text on failure.
    finished = Signal(bool, str)

    def __init__(self, cfg, parent=None):
        super().__init__(parent)
        self.cfg = cfg
        self._worker = None
        self._row: int | None = None
        self._status: int | None = None
        #: The failure in the interface's language; the log keeps the English.
        self._shown_failure: str | None = None

    @property
    def running(self) -> bool:
        return self._worker is not None

    def start(self, force: bool = False, kind: str | None = None) -> bool:
        """Begin the update; False (and nothing started) when one is running.

        `kind` is what the log says: 'manual' for a button, 'force' for the
        forced one, 'auto' for the clock. The clock passes it by name and never
        as the first argument, which would read as `force`.
        """
        from ui.workers.task import TaskWorker

        if self.running:
            return False
        self._row = self._log_begin(kind or ("force" if force else "manual"))
        self._status = None
        self._shown_failure = None
        self._logged_failure = None
        worker = TaskWorker(self._work, force=force)
        worker.progress.connect(self.progress)
        worker.finished_ok.connect(self._done)
        worker.failed.connect(self._failed)
        self._worker = worker
        self.started.emit()
        worker.start()
        return True

    def _work(self, report, force: bool = False):
        """The worker's body: `_run_update`, remembering the HTTP code of a failure."""
        try:
            return _run_update(self.cfg, force=force,
                               report=lambda line: report(str(shown(line))))
        except Exception as exc:
            self._logged_failure = str(net.reason(exc))
            self._shown_failure = str(shown(net.reason(exc)))
            self._status = reference_mod.error_status(exc)
            raise

    def _log_begin(self, kind: str) -> int | None:
        try:
            connection = dbq.connect(self.cfg.db_path)
            try:
                return reference_mod.begin(connection, fetch_mod.utcnow(), kind)
            finally:
                connection.close()
        except Exception:  # noqa: BLE001 - no log is no reason not to update
            return None

    def _log_end(self, status: int | None, detail: str) -> None:
        row, self._row = self._row, None
        if row is None:
            return
        try:
            # Opened after the build: it replaces tables, not the log.
            connection = dbq.connect(self.cfg.db_path)
            try:
                reference_mod.end(connection, row, status, detail)
            finally:
                connection.close()
        except Exception:  # noqa: BLE001
            pass

    def _done(self, result) -> None:
        self._worker = None
        self._log_end(None, reference_mod.success_text(result))
        self.finished.emit(True, "")

    def _failed(self, message: str) -> None:
        self._worker = None
        self._log_end(self._status, self._logged_failure or message)
        self.finished.emit(False, self._shown_failure or message)

    def wait(self, msec: int = 5000) -> None:
        """For tests and shutdown: let a running worker end."""
        if self._worker is not None:
            self._worker.wait(msec)


class _Breaking(QLabel):
    """A label that asks for one line, and breaks only where the window has
    less: a plain wrapping label breaks in a wide window too."""

    def sizeHint(self):
        hint = super().sizeHint()
        line = self.fontMetrics().horizontalAdvance(self.text())
        hint.setWidth(line + theme.px(0.2))
        hint.setHeight(self.heightForWidth(hint.width()))
        return hint


def _broken(text: str = "") -> QLabel:
    """A form's label that breaks into lines in a narrow window."""
    label = _Breaking(text)
    label.setWordWrap(True)
    # Without a width of its own a wrapped label asks for more than its
    # longest word, and the form beside it is pushed out of a narrow window.
    label.setMinimumWidth(theme.px(5))
    return label


class SettingsView(QWidget):
    def __init__(self, cfg, parent=None, relic_panel=None, update_job=None):
        super().__init__(parent)
        self.cfg = cfg
        #: The fields `_sized` gave a width, to size them again.
        self._fields: list = []
        #: Shared with the Setup page (see UpdateJob); a page built alone makes
        #: its own.
        self.update_job = update_job or UpdateJob(cfg, self)
        # Handed in rather than looked up through the window: this page is
        # built before it is added to one, so asking the window for the panel
        # found nothing and the relic group silently showed its "no panel"
        # state instead of the test button.
        self.relic_panel = relic_panel
        self._build_ui()
        self.update_job.progress.connect(self.log_view.appendPlainText)
        self.update_job.started.connect(self._on_update_started)
        self.update_job.finished.connect(self._on_update_finished)
        if self.update_job.running:
            self._on_update_started()
        self._refresh_data_status()
        self._refresh_pictures()

    def refresh(self):
        self._refresh_language()
        self._refresh_data_status()
        self._refresh_pictures()
        self._refresh_rotation()

    # -- layout --------------------------------------------------------
    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(*theme.page_margins())
        outer.setSpacing(theme.px(0.4))

        title = QLabel(t("Settings"))
        title.setObjectName("ViewTitle")
        subtitle = QLabel(t("How the tracker looks, the game data behind the "
                            "recommendations, how a reward screen is captured "
                            "and what counts as a quick fissure. First-time "
                            "steps are on the Setup page."))
        subtitle.setObjectName("ViewSubtitle")
        subtitle.setWordWrap(True)
        outer.addWidget(title)
        outer.addWidget(subtitle)
        outer.addSpacing(theme.px(0.8))

        self._build_footer = None
        self.tabs = QTabWidget()
        self.tabs.setTabBar(WholeTabBar())
        outer.addWidget(self.tabs, 1)

        # Where the settings live and which build is running, at the bottom in
        # the size such things deserve. It was the first thing on the page,
        # above everything the page is for.
        from wft import version as version_mod

        footer_row = QHBoxLayout()
        footer = ElidedLabel(t(
            "{source}   ·   Version {number}   ·   {build}   ·   {time}",
            source=self.cfg.source, number=version_mod.number(),
            build=shown(version_mod.describe()),
            time=shown(dated(version_mod.committed_at()))))
        footer.setStyleSheet(theme.text("micro", theme.TEXT_FAINT))
        self.version_footer = footer
        footer_row.addWidget(footer, 1)
        self.whatsnew_button = WrapButton(t("What's new"))
        self.whatsnew_button.clicked.connect(self._open_whatsnew)
        footer_row.addWidget(self.whatsnew_button)
        outer.addLayout(footer_row)

        # One page per tab, each scrolling on its own when it is taller than
        # the window. The Rewards page keeps its layout (`rewards_layout`) so a
        # later group can be appended to it.
        self._tab_names: list[str] = []
        # Both languages in one place: the tracker's own and the game's.
        self._tab(N_("Appearance"), [self._appearance_group(),
                                     self._interface_language_group(),
                                     self._language_group()])
        self._tab(N_("Game data"), [self._data_group(), self._rotation_group(),
                                    self._updates_group()])
        self._tab(N_("Capture"), [self._capture_group(), self._pictures_group()])
        self.rewards_layout = self._tab(
            N_("Rewards"), [self._relic_status_group(), self._prices_group(),
                            self._ranking_group()])
        self._tab(N_("Fissures"), [self._fissures_group()])
        self._tab(N_("Reset"), [self._reset_group()])

    def _tab(self, name: str, groups) -> QVBoxLayout:
        """Add a scrolling tab holding `groups`; returns its layout."""
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        body = QWidget()
        scroll.setWidget(body)
        layout = QVBoxLayout(body)
        layout.setSpacing(theme.px(1.2))
        layout.setContentsMargins(0, theme.px(0.8), theme.px(0.8), 0)
        for group in groups:
            layout.addWidget(group)
        layout.addStretch(1)
        self._tab_names.append(name)
        self.tabs.addTab(scroll, shown(name))
        return layout

    def show_tab(self, name: str) -> None:
        """Bring the tab called `name` (its English name) to the front; an
        unknown name is ignored."""
        for index, known in enumerate(self._tab_names):
            if known == name:
                self.tabs.setCurrentIndex(index)
                return

    def _open_whatsnew(self) -> None:
        from ui.views import whatsnew_dialog

        whatsnew_dialog.open_from_settings(self)

    def _appearance_group(self) -> QGroupBox:
        """Theme and text size, applied as they are chosen.

        Both earlier attempts had these and both were right to: the palettes
        below are carried over from them. Applying on change rather than behind
        a Save button matters more than usual here - the only way to judge a
        theme is to look at it.
        """
        group = QGroupBox(t("Appearance"))
        grid = QGridLayout(group)
        grid.setHorizontalSpacing(theme.px(0.95))
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setColumnStretch(2, 1)

        grid.addWidget(_broken(t("Theme")), 0, 0)
        self.theme_box = QComboBox()
        for name in theme.names():
            self.theme_box.addItem(shown(theme.LABELS.get(name, name)), name)
        self.theme_box.setCurrentIndex(self.theme_box.findData(theme.active()))
        self.theme_box.currentTextChanged.connect(self._apply_appearance)
        grid.addWidget(self._sized(self.theme_box), 0, 1, 1, 2)

        grid.addWidget(_broken(t("Text size")), 1, 0)
        size_row = QHBoxLayout()
        self.font_slider = QSlider(Qt.Horizontal)
        self.font_slider.setRange(theme.MIN_FONT_PT, theme.MAX_FONT_PT)
        self.font_slider.setValue(theme.font_size())
        self.font_slider.setPageStep(1)
        # Applied when the knob is let go, not on every step of the drag:
        # each step restyled the whole application, which resized the slider
        # under the pointer, so the knob slid away from the hand dragging it.
        # The number beside it follows the drag.
        self.font_slider.setTracking(False)
        self.font_slider.valueChanged.connect(self._apply_appearance)
        self.font_slider.sliderMoved.connect(
            lambda size: self.font_value.setText(t("{size} pt", size=size)))
        # A slider the width of the window moves eight points across a metre of
        # travel. Measured in line heights rather than characters: a slider has
        # no text, so counting glyph widths gave it fifty pixels.
        span = theme.MAX_FONT_PT - theme.MIN_FONT_PT + 1
        self.font_slider.setMinimumWidth(
            self.font_slider.fontMetrics().height() * span // 8)
        self.font_slider.setMaximumWidth(
            self.font_slider.fontMetrics().height() * span // 2)
        size_row.addWidget(self.font_slider, 100)
        size_row.addSpacing(theme.px(0.7))
        self.font_value = QLabel(t("{size} pt", size=theme.font_size()))
        self.font_value.setMinimumWidth(theme.px(3.1))
        size_row.addWidget(self.font_value)
        size_row.addStretch(1)
        grid.addLayout(size_row, 1, 1)

        grid.addWidget(_broken(t("Dismissed readings")), 2, 0)
        # The button beside the text, and under it in a narrow window.
        dismissed = FlowRow(spacing=theme.px(1))
        self.learned_label = _broken()
        dismissed.add(self.learned_label)
        forget = self.forget_btn = WrapButton(t("Forget all"))
        forget.setToolTip(
            t("Ask about these readings again on the next import."))
        forget.clicked.connect(self._forget_learned)
        dismissed.add(forget)
        grid.addWidget(dismissed, 2, 1, 1, 2)
        self._refresh_learned()

        grid.setColumnStretch(1, 1)
        return group

    def _refresh_learned(self):
        """How many readings the review has been told to stop asking about."""
        from wft.data import db as db_mod

        try:
            connection = db_mod.connect(self.cfg.db_path)
            try:
                count = len(db_mod.learned_ignores(connection))
            finally:
                connection.close()
        except Exception:  # noqa: BLE001
            # A database that cannot be read is not a reason for Settings to be
            # missing. It is the page somebody would go to in order to rebuild
            # it, so it has to open when everything else has failed.
            self.forget_btn.setEnabled(False)
            self.learned_label.setText(
                t("The database could not be read — use Update now below to "
                  "rebuild it."))
            return
        self.forget_btn.setEnabled(bool(count))
        self.learned_label.setText(
            t("{count} reading(s) dismissed during past imports", count=count)
            if count else t("none yet"))

    def _forget_learned(self):
        """Undo every dismissal, for when one was a mistake.

        All of them rather than one at a time: a wrong dismissal is noticed as
        "something is missing from my inventory" long after the fact, without a
        name attached, so picking the culprit out of a list is not a thing
        anyone can do. Re-answering a review is cheap by comparison.
        """
        from wft.data import db as db_mod

        connection = db_mod.connect(self.cfg.db_path)
        removed = db_mod.forget_ignores(connection)
        connection.close()
        self._refresh_learned()
        QMessageBox.information(
            self, t("Dismissals cleared"),
            plain(t("Forgot {count} dismissed reading(s). The next import will "
                    "ask about them again.", count=removed)))

    def _apply_appearance(self):
        name = self.theme_box.currentData()
        size = self.font_slider.value()
        self.font_value.setText(t("{size} pt", size=size))

        application = QApplication.instance()
        if application is not None:
            with widths_held(application):
                sheet = theme.apply(name, size)
                # The font first: paddings given in ems are measured against
                # the font in force when the stylesheet arrives, and the other
                # way round they stayed those of the size before.
                application.setFont(theme.base_font(size))
                application.setStyleSheet(sheet)
            # The fields' width is in ems of the text just changed.
            for field in self._fields:
                self._sized(field)

        # The stylesheet covers everything set through it, but not colours a
        # view chose in Python - a red "need 2 more", a green section heading.
        # Those were read from the old theme when the widget was built, so the
        # page has to be rebuilt to pick up the new one. This page only: the
        # window rebuilds every other one as it shows it, and rebuilding them
        # here asked the fissure and riven services each time.
        self._refresh_shown_page()

        settings_io.set_value("display", "theme", name)
        settings_io.set_value("display", "font_size", str(size))

    def _refresh_shown_page(self):
        """Rebuild the page on display from the database and the theme as they
        are now."""
        refresh = getattr(self.window(), "refresh_shown_page", None)
        if callable(refresh):
            refresh()

    def _data_group(self) -> QGroupBox:
        group = QGroupBox(t("Reference data"))
        v = QVBoxLayout(group)

        self.status_label = QLabel(t("Checking..."))
        self.status_label.setWordWrap(True)
        self.counts_label = QLabel("")
        self.counts_label.setStyleSheet(f"color: {theme.TEXT_DIM};")
        self.counts_label.setWordWrap(True)

        v.addWidget(self.status_label)
        v.addWidget(self.counts_label)

        # The switch of the daily run, saved like the ones on the Import
        # page: into the user's config file and into the running configuration.
        self.auto_box = WrapCheckBox(
            t("Update the reference data by itself, once a day"))
        self.auto_box.setChecked(reference_mod.enabled(self.cfg))
        self.auto_box.toggled.connect(self._set_auto_update)
        v.addWidget(self.auto_box)
        self.auto_label = QLabel("")
        self.auto_label.setTextFormat(Qt.PlainText)
        self.auto_label.setWordWrap(True)
        self.auto_label.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(self.auto_label)
        self.fail_label = QLabel("")
        self.fail_label.setTextFormat(Qt.PlainText)
        self.fail_label.setWordWrap(True)
        self.fail_label.setStyleSheet(f"color: {theme.WARN};")
        self.fail_label.setVisible(False)
        v.addWidget(self.fail_label)

        buttons = FlowRow(spacing=theme.px(0.4))
        self.update_btn = WrapButton(t("Update now"))
        self.update_btn.setObjectName("Primary")
        self.update_btn.clicked.connect(self._start_update)
        self.force_btn = WrapButton(t("Force re-download"))
        self.force_btn.clicked.connect(lambda: self._start_update(force=True))
        buttons.add(self.update_btn)
        buttons.add(self.force_btn)
        v.addWidget(buttons)

        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        self.log_view.setMaximumBlockCount(500)
        # 11em: the 160px it was at 11pt, which is 8 lines there and 4.3 at
        # 20pt. In ems it is the same number of lines at every size.
        self.log_view.setFixedHeight(theme.px(11))
        self.log_view.setVisible(False)
        v.addWidget(self.log_view)

        return group

    def _interface_language_group(self) -> QGroupBox:
        """The language of the tracker's own texts, saved when chosen.

        It is read once, at the start, so a change that would show another
        language says so and offers the restart.
        """
        group = QGroupBox(t("Interface language"))
        v = QVBoxLayout(group)
        row = FlowRow(spacing=theme.px(0.4))
        row.add(QLabel(t("The tracker is in")))
        self.interface_box = WideComboBox()
        for code in uilang.SETTINGS:
            # A language is named in itself.
            self.interface_box.addItem(
                t("Automatic (the system's language)") if code == i18n.AUTO
                else uilang.listed(code), code)
        self.interface_box.setCurrentIndex(
            self.interface_box.findData(uilang.chosen(self.cfg)))
        self.interface_box.currentIndexChanged.connect(self._save_interface_language)
        row.add(self.interface_box)
        v.addWidget(row)
        note = QLabel(t("This decides the language of the tracker's own window, "
                        "overlay and messages; the names of things in the game "
                        "follow the game language below. It is read when the "
                        "tracker starts."))
        note.setWordWrap(True)
        note.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(note)
        self.interface_label = QLabel("")
        self.interface_label.setTextFormat(Qt.PlainText)
        self.interface_label.setWordWrap(True)
        self.interface_label.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(self.interface_label)
        restart_row = QHBoxLayout()
        self.restart_label = QLabel("")
        self.restart_label.setTextFormat(Qt.PlainText)
        self.restart_label.setWordWrap(True)
        self.restart_label.setStyleSheet(theme.text("small", theme.WARN))
        restart_row.addWidget(self.restart_label, 1)
        self.restart_btn = WrapButton(t("Restart now"))
        self.restart_btn.clicked.connect(self._restart_for_language)
        restart_row.addWidget(self.restart_btn)
        v.addLayout(restart_row)
        self._refresh_interface_language()
        return group

    def _refresh_interface_language(self) -> None:
        # What runs now was chosen at the start; the setting may say otherwise
        # by now.
        running = i18n.active()
        following, source = i18n.choice(uilang.chosen(self.cfg))
        if following == running:
            said = uilang.describe(running, source)
        else:
            said = i18n.NAMES[running]
        self.interface_label.setText(t("In use: {language}.", language=said))
        pending = following != running
        self.restart_label.setText(
            t("After a restart the tracker is in {language}.",
              language=i18n.NAMES[following]) if pending else "")
        self.restart_label.setVisible(pending)
        self.restart_btn.setVisible(pending)

    def _save_interface_language(self, _index: int) -> None:
        try:
            settings_io.save_value(self.cfg, "interface", "language",
                                   self.interface_box.currentData())
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        self._refresh_interface_language()

    def _restart_for_language(self) -> None:
        if self.update_job.running:
            QMessageBox.information(
                self, t("Update running"),
                t("The game data is being updated. Wait until it has finished, "
                  "then restart."))
            return
        # A reading that is not written yet lives in the page alone.
        imports = getattr(self.window(), "_pages", {}).get("Import")
        if imports is not None and imports.stack.currentIndex() and not self._confirm(
                t("Restart the tracker?"),
                t("What the Import page has read and not yet written is lost.")
                + "\n\n" + t("Restart now?"),
                t("Restart")):
            return
        self._restart()

    #: What the list of the game's language offers, by setting value.
    LANGUAGE_CHOICES = {gamelang.AUTO: N_("Automatic (from the game's log)"),
                        **{code: language.label for code, language
                           in gamelang.LANGUAGES.items()}}

    def _language_group(self) -> QGroupBox:
        """The language the game is set to, saved when chosen."""
        group = QGroupBox(t("Game language"))
        v = QVBoxLayout(group)
        row = FlowRow(spacing=theme.px(0.4))
        row.add(QLabel(t("The game is set to")))
        self.language_box = WideComboBox()
        chosen = str(self.cfg.get("game.language", gamelang.AUTO)).strip().lower()
        codes = list(gamelang.SETTINGS)
        # One that is not released and set in the configuration is shown too.
        if chosen in gamelang.LANGUAGES and chosen not in codes:
            codes.append(chosen)
        for code in codes:
            name = shown(self.LANGUAGE_CHOICES[code])
            if code != gamelang.AUTO and gamelang.of(code).untried:
                name = t("{language} (not tried on a real game)", language=name)
            self.language_box.addItem(name, code)
        self.language_box.setCurrentIndex(
            max(0, self.language_box.findData(chosen)))
        self.language_box.currentIndexChanged.connect(self._save_language)
        row.add(self.language_box)
        v.addWidget(row)
        note = QLabel(t("This decides how the reward screen is read and how its "
                        "rewards are named, not the language of the tracker's own "
                        "texts. It applies to the next reading. The names of "
                        "another language come with the next game data update."))
        note.setWordWrap(True)
        note.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(note)
        self.language_label = QLabel("")
        self.language_label.setTextFormat(Qt.PlainText)
        self.language_label.setWordWrap(True)
        v.addWidget(self.language_label)
        self._refresh_language()
        return group

    def _refresh_language(self) -> None:
        found = gamelang.current(self.cfg)
        lacking = []
        if found.code != gamelang.DEFAULT:
            lacking = [text for text in (
                gamelang.ocr_problem(found.code),
                localnames.missing_text(self.cfg, found.code)) if text]
        self.language_label.setText(
            " ".join([t("In use: {language}.", language=found.describe())]
                     + [f"{shown(text)}." for text in lacking]))
        self.language_label.setStyleSheet(
            theme.text("small", theme.WARN if lacking else theme.TEXT_DIM))

    def _save_language(self, _index: int) -> None:
        try:
            settings_io.save_value(self.cfg, "game", "language",
                                   self.language_box.currentData())
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        self._refresh_language()

    def _rotation_group(self) -> QGroupBox:
        """The rotation through the prices of mods and arcanes: its switch,
        its pace, how long a price is kept, and where it stands."""
        from ui.workers import price_rotation
        from wft.market import upgrades

        group = QGroupBox(t("Prices of mods and arcanes"))
        v = QVBoxLayout(group)
        v.setSpacing(theme.px(0.7))
        self.rotation_box = WrapCheckBox(
            t("Fetch the prices of mods and arcanes by itself"))
        self.rotation_box.setChecked(upgrades.enabled(self.cfg))
        self.rotation_box.toggled.connect(
            lambda on: self._save_rotation("market_rotation", bool(on)))
        v.addWidget(self.rotation_box)
        note = QLabel(t(
            "While the tracker is open it asks warframe.market by itself, one "
            "request for each mod or arcane, what you hold first. Prices of "
            "Prime parts still come only when you press a button or the "
            "reward hotkey."))
        note.setWordWrap(True)
        note.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(note)

        def spin(label, key, low, high, value, suffix):
            v.addWidget(_broken(label))
            box = QSpinBox()
            box.setRange(low, high)
            box.setSuffix(suffix)
            # A number outside becomes the nearest allowed one.
            box.setCorrectionMode(QAbstractSpinBox.CorrectToNearestValue)
            # Set before the signal: showing a value writes nothing.
            box.setValue(round(value))
            box.valueChanged.connect(
                lambda number: self._save_rotation(key, int(number)))
            v.addWidget(box, 0, Qt.AlignLeft)
            return box

        self.rotation_pace_spin = spin(
            t("Requests a minute, at most"), "market_rotation_per_minute",
            upgrades.MIN_PER_MINUTE, upgrades.MAX_PER_MINUTE,
            upgrades.per_minute(self.cfg), "")
        self.rotation_days_spin = spin(
            t("Ask for a price again after"), "market_rotation_hold_days",
            upgrades.HOLD_DAYS_MIN, upgrades.HOLD_DAYS_MAX,
            upgrades.hold_days(self.cfg), t(" days"))
        self.rotation_status = QLabel("")
        self.rotation_status.setTextFormat(Qt.PlainText)
        self.rotation_status.setWordWrap(True)
        v.addWidget(self.rotation_status)
        self.rotation = price_rotation.shared(self.cfg)
        self.rotation.changed.connect(self._refresh_rotation)
        self._refresh_rotation()
        return group

    def _save_rotation(self, key: str, value) -> None:
        try:
            settings_io.save_value(self.cfg, "sources", key, value)
        except OSError as exc:
            # The choice still counts for this run: a box switched off must
            # not leave the rotation asking.
            self.cfg.override(f"sources.{key}", value)
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
        self.rotation.settings_changed()

    def _refresh_rotation(self) -> None:
        from wft.market import client as market, upgrades

        status = self.rotation.status()
        age = market.hours_words(upgrades.rotation_pause_hours(self.cfg),
                                 dative=True)
        said = []
        if status.total:
            said.append(t("{current} of {total} prices are current.",
                          current=status.total - status.due, total=status.total))
        else:
            said.append(t("warframe.market's item list has no mods or arcanes "
                          "stored yet."))
        if not status.enabled:
            said.append(t("Switched off."))
        elif status.fetching:
            said.append(t("Asking warframe.market now."))
        elif status.paused:
            said.append(t("Paused: warframe.market refused a request less than "
                          "{age} ago.", age=age))
        elif status.offline_until is not None:
            said.append(t("Waiting until {time}: the last request got no "
                          "answer or failed.",
                          time=f"{status.offline_until:%H:%M}"))
        elif status.held_back:
            said.append(t("Waiting while a page looks up prices."))
        elif status.ready:
            said.append(t("Asking for them one after the other."))
        elif status.due:
            said.append(t("Waiting: the requests for the rest failed; they are "
                          "asked again after {age}.", age=age))
        elif status.total:
            said.append(t("Resting: no price is old enough to ask for again."))
        if status.last_name is not None:
            said.append(t("Last fetched: {name}, {when}.", name=status.last_name,
                          when=dated(status.last_at, time=True)))
        self.rotation_status.setText(" ".join(said))

    def _updates_group(self) -> QGroupBox:
        """Whether a newer release of the tool exists: a switch and a button."""
        from ui.workers import update_check
        from wft import updatecheck

        group = QGroupBox(t("Program updates"))
        v = QVBoxLayout(group)
        self.update_check_box = WrapCheckBox(
            t("Look for a new version of the tool by itself, once a day"))
        self.update_check_box.setChecked(updatecheck.enabled(self.cfg))
        self.update_check_box.toggled.connect(self._set_update_check)
        v.addWidget(self.update_check_box)
        note = QLabel(t("This asks GitHub, where the tool is published, for the "
                        "number of the newest release - one request, nothing is "
                        "sent about you, nothing is downloaded or installed. "
                        "When there is a newer one, a notice with a link "
                        "appears at the top of the window."))
        note.setWordWrap(True)
        note.setStyleSheet(theme.text("small", theme.TEXT_DIM))
        v.addWidget(note)
        row = QHBoxLayout()
        self.update_check_btn = WrapButton(t("Check for updates"))
        self.update_check_btn.clicked.connect(self._check_for_updates)
        row.addWidget(self.update_check_btn)
        row.addStretch(1)
        v.addLayout(row)
        self.update_check_label = QLabel("")
        self.update_check_label.setTextFormat(Qt.PlainText)
        self.update_check_label.setWordWrap(True)
        v.addWidget(self.update_check_label)
        self.update_checker = update_check.shared(self.cfg)
        self.update_checker.started.connect(self._update_check_started)
        self.update_checker.finished.connect(self._update_check_finished)
        self.update_check_btn.setEnabled(not self.update_checker.busy)
        return group

    def _set_update_check(self, on: bool) -> None:
        settings_io.save_value(self.cfg, "updates", "auto_check", bool(on))

    def _check_for_updates(self) -> None:
        if not self.update_checker.start("manual"):
            self.update_check_label.setText(t("Could not start a check."))
            self.update_check_label.setStyleSheet(f"color: {theme.WARN};")

    def _update_check_started(self) -> None:
        self.update_check_btn.setEnabled(False)
        self.update_check_label.setText(t("Checking..."))
        self.update_check_label.setStyleSheet("")

    def _update_check_finished(self, result: dict) -> None:
        self.update_check_btn.setEnabled(True)
        # An automatic check says nothing here; the notice at the top is its voice.
        if not result.get("manual"):
            return
        from wft import version as version_mod

        kind = result["kind"]
        if kind == "newer":
            text, colour = (t("Version {version} is available (you have "
                              "{current}). See the notice at the top of the "
                              "window.", version=result['version'],
                              current=version_mod.number()), theme.GOOD)
        elif kind == "current":
            text, colour = (t("You are up to date: {version}.",
                              version=version_mod.number()), theme.GOOD)
        else:
            text, colour = (t("Could not check: {message}.",
                              message=result['message']), theme.WARN)
        self.update_check_label.setText(text)
        self.update_check_label.setStyleSheet(f"color: {colour};")

    def _capture_group(self) -> QGroupBox:
        group = QGroupBox(t("Capture"))
        grid = QGridLayout(group)
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setHorizontalSpacing(theme.px(0.8))
        # The last column takes the slack, so the fields keep their own width
        # instead of being stretched to the window.
        grid.setColumnStretch(1, 3)
        grid.setColumnStretch(3, 1)
        row = 0

        grid.addWidget(_broken(t("Game window name")), row, 0)
        self.window_class_edit = QLineEdit(str(self.cfg.get("game.window_class", "")))
        # Spanning the empty columns too: a narrow window has no room to spare.
        self.window_class_edit.setCursorPosition(0)    # a narrow field shows the start
        grid.addWidget(self._sized(self.window_class_edit), row, 1, 1, 3)
        detect_btn = WrapButton(t("Detect..."))
        detect_btn.clicked.connect(self._detect_window)
        row += 1
        grid.addWidget(detect_btn, row, 1, 1, 3, Qt.AlignLeft)
        row += 1

        grid.addWidget(_broken(t("Hotkey")), row, 0)
        self.hotkey_edit = QLineEdit(str(self.cfg.get("hotkey.key", "")))
        self.hotkey_edit.setPlaceholderText(t("Key name, e.g. F8"))
        grid.addWidget(self._sized(self.hotkey_edit), row, 1, 1, 3)
        row += 1

        # The same widget as on the Setup page: press the key instead of typing
        # its evdev name. It saves and applies the key itself, so the field
        # follows it rather than the other way round.
        self.key_picker = KeyPicker(self.cfg, with_check_button=False)
        self.key_picker.picked.connect(self.hotkey_edit.setText)
        grid.addWidget(self.key_picker, row, 0, 1, 4)
        row += 1

        self.detect_list = QListWidget()
        self.detect_list.setObjectName("PickList")
        self.detect_list.setVisible(False)
        self.detect_list.setMaximumHeight(theme.px(9.5))
        self.detect_list.itemDoubleClicked.connect(self._pick_detected_window)
        grid.addWidget(self.detect_list, row, 0, 1, 4)
        row += 1

        # The reward regions were never measured — `wft/relic/regions.py` says
        # so in its own comment, and a live capture once read "SELEC A INVEN"
        # off the sell screen because the estimate pointed there. They cannot
        # be measured from here either: only the person in front of the game
        # can say where the row is. The config file has been telling people to
        # run `wf calibrate` since before this existed.
        calibrate_row = QVBoxLayout()
        calibrate_row.setSpacing(theme.px(0.4))
        calibrate_btn = WrapButton(t("Calibrate reward regions..."))
        calibrate_btn.clicked.connect(self._calibrate_regions)
        calibrate_row.addWidget(calibrate_btn, 0, Qt.AlignLeft)
        calibrate_note = QLabel(
            t("One dragged box on a screenshot of a reward screen, and the "
              "Rewards page knows where to look — with a test that reads the "
              "names back before you trust it."))
        calibrate_note.setWordWrap(True)
        calibrate_note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        calibrate_row.addWidget(calibrate_note)
        # Across all four columns, the last of which takes the slack: the note
        # was wrapped at 350px with the right half of the card empty.
        grid.addLayout(calibrate_row, row, 0, 1, 4)
        row += 1

        # Which values the reward row is read with: nothing else shows that an
        # older calibration in config.toml overrides the measured ones.
        self.measured_btn = WrapButton(t("Use the measured values"))
        self.measured_btn.setToolTip(t(
            "Remove your own reward-row values from config.toml, so the values "
            "measured for the program apply again."))
        self.measured_btn.clicked.connect(self._use_measured_regions)
        grid.addWidget(self.measured_btn, row, 0, 1, 4, Qt.AlignLeft)
        row += 1

        self.regions_status = QLabel("")
        self.regions_status.setStyleSheet(f"color: {theme.TEXT_DIM};")
        self.regions_status.setWordWrap(True)
        grid.addWidget(self.regions_status, row, 0, 1, 4)
        row += 1
        self._refresh_regions_status()

        # Saved the moment it is clicked and in force at once: it is a switch,
        # not a field that waits for the button below.
        self.notify_box = WrapCheckBox(
            t("Show the recommendation as a desktop notification"))
        self.notify_box.setChecked(bool(self.cfg.get("notifications.enabled", True)))
        self.notify_box.toggled.connect(self._save_notifications)
        grid.addWidget(self.notify_box, row, 0, 1, 4)
        row += 1

        # Where KDE would mute it anyway: on a default Plasma the box above
        # does nothing while the game is fullscreen, and nothing else says so.
        from wft import readiness

        self.notify_note = QLabel(shown(readiness.FULLSCREEN_DND_HINT))
        self.notify_note.setWordWrap(True)
        self.notify_note.setStyleSheet(f"color: {theme.WARN};")
        self.notify_note.setVisible(
            bool(readiness.notifications_held_in_fullscreen()))
        grid.addWidget(self.notify_note, row, 0, 1, 4)
        row += 1

        save_btn = WrapButton(t("Save capture settings"))
        save_btn.setObjectName("Primary")
        save_btn.clicked.connect(self._save_capture_settings)
        grid.addWidget(save_btn, row, 0, 1, 2)

        return group

    def _pictures_group(self) -> QGroupBox:
        """Keeping a picture of every reward screen.

        Every control saves the moment it is changed, like the notification
        switch above; the paths and the count come from
        `wft.relic.kept_pictures`, the code that writes them.
        """
        group = QGroupBox(t("Reward pictures"))
        grid = QGridLayout(group)
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setHorizontalSpacing(theme.px(0.8))
        grid.setColumnStretch(1, 3)
        grid.setColumnStretch(3, 1)
        row = 0

        self.keep_box = WrapCheckBox(
            t("Keep a picture of every reward screen"))
        self.keep_box.setChecked(bool(self.cfg.get("capture.keep_rewards", False)))
        self.keep_box.toggled.connect(self._save_keep)
        grid.addWidget(self.keep_box, row, 0, 1, 4)
        row += 1

        grid.addWidget(_broken(t("Folder")), row, 0)
        self.keep_dir_edit = QLineEdit(
            str(self.cfg.get("capture.keep_rewards_dir", "") or ""))
        self.keep_dir_edit.setReadOnly(True)
        grid.addWidget(self._sized(self.keep_dir_edit), row, 1, 1, 3)
        row += 1

        buttons = FlowRow(spacing=theme.px(0.4))
        self.keep_choose_btn = WrapButton(t("Choose folder..."))
        self.keep_choose_btn.clicked.connect(self._choose_keep_dir)
        buttons.add(self.keep_choose_btn)
        self.keep_open_btn = WrapButton(t("Open folder"))
        self.keep_open_btn.clicked.connect(self._open_keep_dir)
        buttons.add(self.keep_open_btn)
        grid.addWidget(buttons, row, 0, 1, 4)
        row += 1

        # The field below its label: side by side they need a wider window.
        grid.addWidget(_broken(t("Move pictures to the trash after")),
                       row, 0, 1, 4)
        row += 1
        self.keep_days_spin = QSpinBox()
        self.keep_days_spin.setRange(0, 3650)
        self.keep_days_spin.setSpecialValueText(t("never"))
        self.keep_days_spin.setSuffix(t(" days"))
        self.keep_days_spin.setValue(
            int(self.cfg.get("capture.keep_rewards_days", 30) or 0))
        self.keep_days_spin.valueChanged.connect(self._save_keep_days)
        grid.addWidget(self.keep_days_spin, row, 0, 1, 4, Qt.AlignLeft)
        row += 1

        self.keep_status = QLabel("")
        self.keep_status.setWordWrap(True)
        grid.addWidget(self.keep_status, row, 0, 1, 4)
        row += 1

        note = QLabel(t(
            "One picture per reading, one folder per day, about 1.3 MB each at "
            "4K. The pictures show the whole game window, so your squad's "
            "names are on them. Use them to look back at what was on the "
            "screen, or to measure the reading regions. Old day folders are "
            "moved to the trash when the program starts, but only those that "
            "hold nothing except these pictures."))
        note.setWordWrap(True)
        note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        grid.addWidget(note, row, 0, 1, 4)

        self._refresh_pictures()
        return group

    def _refresh_pictures(self) -> None:
        from wft.relic import kept_pictures

        folder = kept_pictures.folder_setting(self.cfg)
        self.keep_dir_edit.setText(str(self.cfg.get("capture.keep_rewards_dir", "") or ""))
        self.keep_open_btn.setEnabled(folder is not None)
        if folder is None:
            self.keep_status.setText(t("No folder chosen"))
            return
        self.keep_status.setText(
            shown(kept_pictures.describe(kept_pictures.summarize(folder))))

    def _save_keep(self, enabled: bool) -> None:
        self._save_capture_value("keep_rewards", bool(enabled))

    def _save_keep_days(self, days: int) -> None:
        self._save_capture_value("keep_rewards_days", int(days))

    def _save_capture_value(self, key: str, value) -> None:
        try:
            settings_io.save_value(self.cfg, "capture", key, value)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))

    def _choose_keep_dir(self) -> None:
        import os

        start = os.path.expanduser(str(self.cfg.get("capture.keep_rewards_dir", "") or "")) \
            or os.path.expanduser("~")
        chosen = QFileDialog.getExistingDirectory(
            self, t("Folder for the reward pictures"), start)
        if not chosen:
            return
        self._save_capture_value("keep_rewards_dir", chosen)
        self._refresh_pictures()

    def _open_keep_dir(self) -> None:
        from wft.relic import kept_pictures

        folder = kept_pictures.folder_setting(self.cfg)
        if folder is None:
            return
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not open"), plain(str(shown(net.reason(exc)))))
            return
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))

    def _sized(self, widget):
        """Give a field the one width every field on this page has.

        A grid column stretches, so a field for "F23" was as wide as the
        window; capped per field by its own number of characters it was 18, 26
        and 28 of them, three widths in two cards. One width, in ems of the
        text: the text size is a setting, and a width in pixels stops matching
        its contents the moment that changes.
        """
        widget.setMinimumWidth(theme.px(6))
        widget.setMaximumWidth(theme.px(22))
        if widget not in self._fields:
            self._fields.append(widget)
        return widget

    # -- data status -----------------------------------------------------
    def _refresh_data_status(self):
        data = data_status.read(self.cfg)
        if not data.readable:
            # There is no data, or what is there cannot be read. Saying so and
            # offering the button that fixes it is the whole job of this
            # panel; failing to build is the one thing it must not do, because
            # this is the page somebody comes to when everything else is
            # broken.
            self.status_label.setText(
                t("No reference data yet, or it could not be read. "
                  "Update now will fetch and rebuild it."))
            self.status_label.setStyleSheet(theme.text("body", theme.WARN))
            self.counts_label.setText("")
            self._refresh_auto_update(data)
            return

        last_update = data.last_update
        remind_days = int(self.cfg.get("update.remind_after_days", 14) or 0)

        if last_update is None:
            self.status_label.setText(
                t("Reference data has never been downloaded. Click \"Update now\" "
                  "to fetch the game's item and relic data before using the tool."))
            self.status_label.setStyleSheet(f"color: {theme.WARN};")
        else:
            age_days = data.age_days
            stamp = dated(local_time(last_update), time=True)
            age = age_phrase(age_days)
            if remind_days and age_days > remind_days:
                self.status_label.setText(t(
                    "Last updated {stamp} — {age}. That is older than the "
                    "configured {days}-day reminder; consider updating.",
                    stamp=stamp, age=age, days=remind_days))
                self.status_label.setStyleSheet(f"color: {theme.WARN};")
            else:
                # The threshold is said here, beside the date it is measured
                # against. It used to be a bare "Remind after (days) 14" among
                # the capture settings, which it has nothing to do with.
                reminder = (t("The line turns into a reminder after {days} days.",
                              days=remind_days) if remind_days else "")
                if self.auto_box.isChecked():
                    # The reminder is for someone who updates by hand; with the
                    # daily run on, the line says that instead.
                    reminder = t("The tool updates it by itself once a day.")
                updated = t("Last updated {stamp} — {age}.", stamp=stamp, age=age)
                self.status_label.setText(f"{updated} {reminder}".rstrip())
                self.status_label.setStyleSheet(f"color: {theme.GOOD};")

        if data.has_counts_row:
            if data.counts_text_ok:
                line = "  ·  ".join(
                    f"{shown(build_mod.COUNT_NAMES.get(k, k))}: "
                    f"{shown(grouped(v)) if type(v) is int else v}"
                    for k, v in data.counts.items())
                # Vault status is the one fact here that rotates on its own.
                # Everything else only changes when the game adds an item; a
                # relic vaulted last month can be back in the drop tables this
                # month, and the ranking leans on it heavily.
                if data.vault_age is not None:
                    line += "\n" + (
                        t("Vault status refreshed {age}.",
                          age=age_phrase(data.vault_age)))
                self.counts_label.setText(line)
            else:
                self.counts_label.setText("")
        else:
            self.counts_label.setText(t("No database built yet."))
        self._refresh_auto_update(data)

    _HOW = {"auto": N_("automatic"), "manual": N_("button"),
            "force": N_("forced re-download")}

    @staticmethod
    def _local(text: str) -> str:
        return dated(fetch_mod.parse_stamp(text).astimezone(), time=True)

    def _refresh_auto_update(self, data) -> None:
        """The lines under the switch: when the next run comes, the last run, a failure."""
        try:
            connection = dbq.connect(self.cfg.db_path)
            try:
                last = reference_mod.last_run(connection)
                when = reference_mod.next_due(connection)
            finally:
                connection.close()
        except Exception:  # noqa: BLE001 - a database that cannot say is shown as empty
            last, when = None, None
        on = self.auto_box.isChecked()
        lines = []
        if on:
            if not (data.readable and data.has_counts_row):
                lines.append(t("Updates itself once a day, but only after the "
                               "first download: that one is the button's."))
            elif when is None or when <= fetch_mod.utcnow():
                lines.append(t("Updates itself once a day; the next check is due now."))
            else:
                lines.append(t("Updates itself once a day; the next check comes "
                               "after {time}.",
                               time=dated(when.astimezone(), time=True)))
        else:
            lines.append(t("Updating by itself is off."))
        if last is not None:
            lines.append(t("Last run {time} ({how}): {detail}",
                           time=self._local(last['at']),
                           how=self._HOW.get(last['kind'], last['kind']),
                           detail=reference_mod.recall(last['detail'])))
        self.auto_label.setText("\n".join(lines))
        failed = (last is not None and last["kind"] == "auto"
                  and not reference_mod.is_ok(last) and last["detail"] != reference_mod.BEGUN)
        if failed:
            retry = fetch_mod.parse_stamp(last["at"]) + fetch_mod.INTERVAL
            text = t("The automatic update of {time} failed: {detail}.",
                     time=self._local(last['at']),
                     detail=reference_mod.recall(last['detail']))
            if on:
                text += " " + t(
                    "It tries again after {time}.",
                    time=dated(retry.astimezone(), time=True))
            self.fail_label.setText(text)
        self.fail_label.setVisible(failed)

    def _set_auto_update(self, on: bool) -> None:
        settings_io.save_value(self.cfg, "update", "auto_fetch", bool(on))
        self._refresh_data_status()

    # -- update job --------------------------------------------------------
    def _start_update(self, force: bool = False):
        self.update_job.start(force=force)

    def _on_update_started(self):
        self.update_btn.setEnabled(False)
        self.force_btn.setEnabled(False)
        self.log_view.setVisible(True)
        self.log_view.clear()

    def _on_update_finished(self, ok: bool, message: str):
        self._refresh_language()
        self.update_btn.setEnabled(True)
        self.force_btn.setEnabled(True)
        self.log_view.appendPlainText(
            t("Done.") if ok else t("Failed: {message}", message=message))
        # A failure can come after the build went through (the vault step is
        # last), so what the page shows about the data may have changed.
        self._refresh_data_status()

    # -- capture settings --------------------------------------------------
    def _relic_status_group(self) -> QGroupBox:
        """Whether the Rewards page can work, and a way to try it.

        This was its own page in the navigation, which put a status readout and
        a test button where the user looked for a feature — and the feature is
        the Rewards page. It is configuration and diagnosis, so it belongs
        beside the capture settings it depends on.
        """
        group = QGroupBox(t("Rewards page"))
        layout = QVBoxLayout(group)
        try:
            from ui.views.relic_control_view import RelicControlView
        except Exception as exc:  # noqa: BLE001 - one broken view is not fatal
            layout.addWidget(QLabel(t("unavailable: {error}", error=shown(net.reason(exc)))))
            return group

        self.relic_control = RelicControlView(
            self.cfg, self.relic_panel, embedded=True)
        layout.addWidget(self.relic_control)

        # Where the log files are, for whoever has to send one.
        from wft import logfile
        self.log_files_note = QLabel(t(
            "Log files: {folder} (one per week, the last {weeks} are kept)",
            folder=logfile.log_dir(self.cfg), weeks=logfile.KEEP_WEEKS))
        self.log_files_note.setWordWrap(True)
        self.log_files_note.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.log_files_note.setStyleSheet(theme.text("small", theme.TEXT_FAINT))
        layout.addWidget(self.log_files_note)
        folder_row = QHBoxLayout()
        self.log_folder_btn = WrapButton(t("Open folder"))
        self.log_folder_btn.clicked.connect(self._open_log_folder)
        folder_row.addWidget(self.log_folder_btn)
        folder_row.addStretch(1)
        layout.addLayout(folder_row)

        # One file to pass on when something is wrong.
        self.reports_note = QLabel()
        self.reports_note.setWordWrap(True)
        self.reports_note.setTextFormat(Qt.PlainText)
        self.reports_note.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.reports_note.setStyleSheet(theme.text("small", theme.TEXT_FAINT))
        layout.addWidget(self.reports_note)
        report_row = FlowRow(spacing=theme.px(0.4))
        self.report_btn = WrapButton(t("Create report"))
        self.report_btn.clicked.connect(self._create_report)
        report_row.add(self.report_btn)
        self.report_folder_btn = WrapButton(t("Open reports folder"))
        self.report_folder_btn.clicked.connect(self._open_report_folder)
        report_row.add(self.report_folder_btn)
        layout.addWidget(report_row)
        self._report_worker = None
        self._refresh_reports_note()
        return group

    def _refresh_reports_note(self, written=None) -> None:
        from wft import report
        count = len(report.saved(self.cfg))
        text = t("Diagnostic reports: {folder} ({count} saved, the last {keep} "
                 "are kept). One text file to pass on when something is wrong; "
                 "nothing is sent.", folder=report.report_dir(self.cfg),
                 count=count, keep=report.KEEP)
        if written is not None:
            text += "\n" + t("Written: {name}", name=written.name)
        self.reports_note.setText(text)

    def _create_report(self) -> None:
        from ui.workers.task import TaskWorker
        from wft import report

        self.report_btn.setEnabled(False)
        worker = TaskWorker(report.write, self.cfg)
        worker.finished_ok.connect(self._report_written)
        worker.failed.connect(self._report_failed)
        self._report_worker = worker
        worker.start()

    def _report_written(self, path) -> None:
        self.report_btn.setEnabled(True)
        self._refresh_reports_note(path)

    def _report_failed(self, message: str) -> None:
        self.report_btn.setEnabled(True)
        QMessageBox.warning(self, t("Create report"), plain(
            t("The report could not be written:\n{message}", message=message)))

    def _open_report_folder(self) -> None:
        from wft import report
        self._open_folder(report.report_dir(self.cfg))

    def _open_log_folder(self):
        from wft import logfile
        self._open_folder(logfile.log_dir(self.cfg))

    def _open_folder(self, folder):
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            QMessageBox.warning(self, t("Open folder"), plain(t(
                "Cannot create {folder}:\n{error}", folder=folder, error=str(exc))))
            return
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))

    def _calibrate_regions(self):
        """Measure the regions, and show a test where the result will be seen."""
        from ui.views.calibrate_dialog import open_dialog

        open_dialog(self.cfg, self, self.relic_panel)
        self._refresh_regions_status()

    def _use_measured_regions(self) -> None:
        from ui.views.calibrate_dialog import use_measured

        use_measured(self.cfg, self)
        self._refresh_regions_status()

    def _refresh_regions_status(self) -> None:
        from wft.relic import regions as regions_mod

        found = regions_mod.configured_overrides(self.cfg)
        self.measured_btn.setVisible(bool(found))
        self.regions_status.setText(
            t("Reward regions: measured values") if not found else
            t("Reward regions: your own calibration in config.toml ({count} values)",
              count=len(found)))

    def _detect_window(self):
        try:
            from wft.capture import window as cap
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, t("Detection failed"), plain(str(shown(net.reason(exc)))))
            return

        try:
            windows = cap.list_windows()
        except Exception as exc:  # noqa: BLE001
            QMessageBox.warning(self, t("Detection failed"), plain(t(
                "Could not query X11 windows:\n{error}", error=error_text(exc))))
            return

        self.detect_list.clear()
        self.detect_list.setVisible(True)
        for entry in windows:
            item = QListWidgetItem(f"{entry.wm_class!r}  —  {entry.title[:50]!r}  "
                                   f"({entry.width}x{entry.height})")
            item.setData(Qt.UserRole, entry.wm_class)
            self.detect_list.addItem(item)
        if not windows:
            self.detect_list.addItem(t("No viewable windows found."))

    def _pick_detected_window(self, item: QListWidgetItem):
        wm_class = item.data(Qt.UserRole)
        if wm_class:
            self.window_class_edit.setText(wm_class)

    def _save_notifications(self, enabled: bool):
        try:
            settings_io.save_value(self.cfg, "notifications", "enabled", enabled)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))

    def _save_capture_settings(self):
        key = self.hotkey_edit.text().strip()
        # A name the listener cannot resolve would be saved and then do nothing,
        # which is how a typed "\\" cost a newcomer their first evening. Refused
        # here, with the way out.
        from wft.capture import keys

        if key and keys.evdev is not None and keys.key_code(key) is None:
            QMessageBox.warning(
                self, t("Not a key name"),
                plain(t("\"{key}\" is not a key name the tool knows (it wants "
                        "names such as F8, PAUSE or BACKSLASH). Use "
                        "\"Choose a key...\" and press the key instead.", key=key)))
            return
        window_class = self.window_class_edit.text().strip()
        if not window_class:
            QMessageBox.warning(
                self, t("No window name"),
                plain(t("Game window name is empty, so nothing was saved. It is "
                        "the name the desktop knows the game's window by, and "
                        "without it no screen can be read. With Warframe running, "
                        "\"Detect...\" lists the open windows: double-click the "
                        "game's.")))
            return
        try:
            path = settings_io.save_value(
                self.cfg, "game", "window_class", window_class)
            settings_io.save_value(self.cfg, "hotkey", "key", key)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))
            return
        self.key_picker.refresh()
        QMessageBox.information(
            self, t("Saved"),
            plain(t("Written to {path}.\nThe hotkey and the window name are in "
                    "use from now on; no restart is needed.", path=path)))

    # -- the order of the recommendation -------------------------------------
    #: What a line of the list says, for someone who has never read the code:
    #: the name, then what it means. Keyed by `score.CRITERIA`.
    RANKING_TEXT = {
        "collection": (N_("A piece your collection still needs"),
                       N_("Missing from a set you have not mastered yet, against "
                          "a duplicate or a piece of a set you already mastered. "
                          "Lines above this one weigh every reward, lines below "
                          "it tell the two kinds apart as before.")),
        "reach": (N_("Hard to get any other way"),
                  N_("Few or no relics left that drop it, and you hold few or none.")),
        "completes": (N_("Finishes a set"),
                      N_("Taking it leaves the set with nothing missing.")),
        "progress": (N_("How far the set already is"),
                     N_("More pieces of its set in hand beats fewer.")),
        "type": (N_("Item type"),
                 N_("Warframe, weapon and so on, by the numbers below.")),
        "set_size": (N_("Smaller set"),
                     N_("Fewer pieces to collect for the same progress.")),
        "relics": (N_("Fewer relics drop it"),
                   N_("Harder to come back for later.")),
        "rarity": (N_("Rarer drop"), N_("Rare before uncommon before common.")),
        "ducats": (N_("More ducats"),
                   N_("Below \"A piece your collection still needs\" only for "
                      "rewards that add nothing to a set (duplicates, pieces of a "
                      "mastered set); above it for every reward.")),
        "platinum": (N_("More platinum"),
                     N_("Below \"A piece your collection still needs\" only for "
                        "rewards that add nothing to a set; above it for every "
                        "reward. A price counts once it is known, so the "
                        "recommendation can still change a moment after the "
                        "reading. Needs \"Look up platinum prices for the reward "
                        "screen\".")),
    }

    def _prices_group(self) -> QGroupBox:
        """Whether the hotkey also looks up platinum prices.

        Saved the moment it is clicked and read at every press, so it is in
        force from the next one.
        """
        from wft.market import reward_prices

        group = QGroupBox(t("Platinum prices"))
        layout = QVBoxLayout(group)
        self.reward_prices_box = WrapCheckBox(
            t("Look up platinum prices for the reward screen"))
        self.reward_prices_box.setChecked(reward_prices.enabled(self.cfg))
        self.reward_prices_box.toggled.connect(self._save_reward_prices)
        layout.addWidget(self.reward_prices_box)
        return group

    def _save_reward_prices(self, enabled: bool):
        try:
            settings_io.save_value(self.cfg, "sources", "market_reward_prices",
                                   enabled)
        except OSError as exc:
            QMessageBox.warning(self, t("Could not save"), plain(str(shown(net.reason(exc)))))

    def _ranking_group(self) -> QGroupBox:
        """In what order the reward screen's options are weighed.

        Two lists. The criteria are moved with the arrows, a strict order; the
        item types have a number each, equal numbers weigh the same. Both are
        saved as they change and read from the config on every reward screen.
        """
        from wft.relic import score as score_mod

        group = QGroupBox(t("Order of the recommendation"))
        layout = QVBoxLayout(group)
        note = QLabel(t("When the Rewards page compares two options, the first "
                        "line of this list that tells them apart decides. "
                        "Line 1 matters most. Forma is always last."))
        note.setWordWrap(True)
        note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(note)

        grid = QGridLayout()
        grid.setColumnStretch(1, 1)
        self.rank_numbers: list[QLabel] = []
        self.rank_names: list[QLabel] = []
        self.rank_hints: list[QLabel] = []
        self.rank_up_btns: list[QPushButton] = []
        self.rank_down_btns: list[QPushButton] = []
        count = len(score_mod.CRITERIA)
        for row in range(count):
            number = QLabel()
            number.setMinimumWidth(theme.px(1.6))
            name = QLabel()
            name.setWordWrap(True)
            hint = QLabel()
            hint.setWordWrap(True)
            hint.setStyleSheet(theme.text("small", theme.TEXT_FAINT))
            text = QVBoxLayout()
            text.setSpacing(0)
            text.addWidget(name)
            text.addWidget(hint)
            up = QPushButton("\u2191")
            down = QPushButton("\u2193")
            up.setToolTip(t("Matters more"))
            down.setToolTip(t("Matters less"))
            # An arrow needs no room beside it; with a button's padding the two
            # held the card wider than a narrow window.
            for arrow in (up, down):
                arrow.setStyleSheet(f"padding-left: {theme.px(0.5)}px; "
                                    f"padding-right: {theme.px(0.5)}px; "
                                    f"min-width: 0;")
            up.clicked.connect(lambda _=False, at=row: self._move_criterion(at, -1))
            down.clicked.connect(lambda _=False, at=row: self._move_criterion(at, 1))
            grid.addWidget(number, row, 0)
            grid.addLayout(text, row, 1)
            grid.addWidget(up, row, 2)
            grid.addWidget(down, row, 3)
            self.rank_numbers.append(number)
            self.rank_names.append(name)
            self.rank_hints.append(hint)
            self.rank_up_btns.append(up)
            self.rank_down_btns.append(down)
        layout.addLayout(grid)

        types_note = QLabel(t("Item type: 1 comes first. The same number means "
                              "the same weight. A type that is not listed counts "
                              "as Anything else."))
        types_note.setWordWrap(True)
        types_note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(types_note)

        from ui.views.library_view import _CATEGORY_LABELS

        self.type_spins: dict[str, QSpinBox] = {}
        types_grid = QGridLayout()
        types_grid.setColumnStretch(2, 1)
        columns = 1
        for index, kind in enumerate(score_mod.ITEM_TYPES):
            spin = QSpinBox()
            spin.setRange(1, score_mod.MAX_TYPE_NUMBER)
            spin.valueChanged.connect(
                lambda value, kind=kind: self._save_item_type(kind, value))
            self.type_spins[kind] = spin
            label = _broken(shown(_CATEGORY_LABELS.get(kind, N_("Anything else"))))
            types_grid.addWidget(label, index // columns, (index % columns) * 2)
            types_grid.addWidget(spin, index // columns, (index % columns) * 2 + 1)
        layout.addLayout(types_grid)

        row = QHBoxLayout()
        self.rank_reset_btn = WrapButton(t("Reset to default"))
        self.rank_reset_btn.clicked.connect(self._reset_ranking)
        row.addWidget(self.rank_reset_btn)
        row.addStretch(1)
        layout.addLayout(row)
        self._sync_ranking()
        return group

    def _sync_ranking(self) -> None:
        """Show the configured order without writing it back."""
        from wft.relic import score as score_mod

        order = score_mod.order_from_config(self.cfg)
        last = len(order.criteria) - 1
        for row, criterion in enumerate(order.criteria):
            title, hint = self.RANKING_TEXT[criterion]
            self.rank_numbers[row].setText(f"{row + 1}.")
            self.rank_names[row].setText(shown(title))
            self.rank_hints[row].setText(shown(hint))
            self.rank_up_btns[row].setEnabled(row > 0)
            self.rank_down_btns[row].setEnabled(row < last)
        numbers = dict(order.types)
        for kind, spin in self.type_spins.items():
            spin.blockSignals(True)
            spin.setValue(numbers[kind])
            spin.blockSignals(False)

    def ranking_criteria(self) -> list[str]:
        """The criteria as listed now, first line first."""
        from wft.relic import score as score_mod

        return list(score_mod.order_from_config(self.cfg).criteria)

    def _move_criterion(self, row: int, step: int) -> None:
        criteria = self.ranking_criteria()
        other = row + step
        if not 0 <= other < len(criteria):
            return
        criteria[row], criteria[other] = criteria[other], criteria[row]
        settings_io.save_value(self.cfg, "ranking", "criteria", criteria)
        self._sync_ranking()

    def _save_item_type(self, kind: str, value: int) -> None:
        settings_io.save_value(self.cfg, "ranking.types", kind, int(value))

    def _reset_ranking(self) -> None:
        """Back to the built-in order: the keys leave the user's file."""
        from wft.relic import score as score_mod

        settings_io.remove_keys(self.cfg, "ranking", ["criteria"])
        settings_io.remove_keys(self.cfg, "ranking.types",
                                list(score_mod.ITEM_TYPES))
        self._sync_ranking()

    # -- fissures ------------------------------------------------------------
    def _fissures_group(self) -> QGroupBox:
        """Which mission types the Fissures page marks as quick.

        One box per mission type the board can show; saved as they are ticked.
        The Fissures page reads the config on every row, so it follows at once.
        """
        from wft.world import fissures as fissures_mod

        group = QGroupBox(t("Quick missions"))
        layout = QVBoxLayout(group)
        note = QLabel(t("The Fissures page marks these mission types in green: "
                        "short runs, ten reactant and out. Void Storms never "
                        "count as quick."))
        note.setWordWrap(True)
        note.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(note)

        self.quick_boxes: dict[str, QCheckBox] = {}
        boxes = FlowRow(spacing=theme.px(1.2))
        for mission in fissures_mod.MISSION_TYPES:
            box = QCheckBox(mission_word(mission))
            box.toggled.connect(self._save_quick_missions)
            self.quick_boxes[mission] = box
            boxes.add(box)
        layout.addWidget(boxes)

        row = QHBoxLayout()
        self.quick_reset_btn = WrapButton(t("Reset to default"))
        self.quick_reset_btn.clicked.connect(self._reset_quick_missions)
        row.addWidget(self.quick_reset_btn)
        row.addStretch(1)
        layout.addLayout(row)
        self._sync_quick_boxes()
        return group

    def _sync_quick_boxes(self) -> None:
        """Show the configured choice without writing it back."""
        from wft.world import fissures as fissures_mod

        fissures_mod.use_config(self.cfg)
        chosen = set(fissures_mod.quick_missions())
        for mission, box in self.quick_boxes.items():
            box.blockSignals(True)
            box.setChecked(mission in chosen)
            box.blockSignals(False)

    def _save_quick_missions(self, _checked: bool = False) -> None:
        from wft.world import fissures as fissures_mod

        picked = [mission for mission, box in self.quick_boxes.items()
                  if box.isChecked()]
        settings_io.save_value(self.cfg, "fissures", "quick_missions", picked)
        fissures_mod.use_config(self.cfg)

    def _reset_quick_missions(self) -> None:
        """Back to the shipped choice: the key leaves the user's file."""
        settings_io.remove_keys(self.cfg, "fissures", ["quick_missions"])
        # remove() took it out of memory too; put the shipped value back.
        from wft.world import fissures as fissures_mod

        self.cfg.override("fissures.quick_missions",
                          list(fissures_mod.QUICK_MISSIONS))
        self._sync_quick_boxes()

    # -- reset ---------------------------------------------------------------
    def _reset_group(self) -> QGroupBox:
        """The two ways back to a clean start.

        Last on the page, below everything that is set up once: these are the
        two buttons on it that throw work away.
        """
        group = QGroupBox(t("Reset"))
        grid = QGridLayout(group)
        grid.setVerticalSpacing(theme.px(0.7))
        grid.setColumnStretch(0, 1)

        rows = (
            (t("Delete my inventory..."), self._delete_inventory,
             t("Your parts, items, relics, mods, arcanes and mastery, with the "
               "import history and the dismissed readings. Settings, game data, "
               "prices and the riven history stay. A backup goes to the trash "
               "first, then the tracker starts again.")),
            (t("Delete everything..."), self._delete_everything,
             t("The inventory as above, the settings, the downloaded game data, "
               "the saved profile, the log files, the diagnostic reports, prices and the riven history. The files go to the trash and the "
               "tracker starts again as on its first launch.")),
        )
        for row, (label, action, text) in enumerate(rows):
            button = WrapButton(label)
            button.clicked.connect(action)
            grid.addWidget(button, 2 * row, 0, Qt.AlignLeft)
            note = QLabel(text)
            note.setWordWrap(True)
            note.setStyleSheet(f"color: {theme.TEXT_DIM};")
            grid.addWidget(note, 2 * row + 1, 0)
        return group

    def _confirm(self, title: str, text: str, action: str) -> bool:
        """Ask once, with Cancel as the default: Enter must not delete."""
        box = QMessageBox(QMessageBox.Warning, title, text, parent=self)
        box.setTextFormat(Qt.PlainText)
        go = box.addButton(action, QMessageBox.DestructiveRole)
        cancel = box.addButton(QMessageBox.Cancel)
        box.setDefaultButton(cancel)
        box.setEscapeButton(cancel)
        box.exec()
        return box.clickedButton() is go

    def _delete_inventory(self):
        """Empty the holdings, then start the program again.

        Again rather than page by page: not every page re-reads the database on
        `refresh` (the Import page has none, and kept listing the deleted
        imports), and a new start is the one refresh that cannot miss a page.
        """
        from ui import reset
        from wft.data import db as db_mod

        if not self._confirm(
                t("Delete your inventory?"),
                t("This deletes every part, item, relic, mod and arcane you own, "
                  "all mastery, the import history and the dismissed readings.\n\n"
                  "Settings, the downloaded game data, prices and the riven "
                  "history stay.\n\nA backup of what is deleted goes to the trash "
                  "first; \"Restore from a backup...\" on the Collection page, "
                  "tab \"Add and correct\", reads it.\n\nThe tracker then starts "
                  "again.") + "\n\n" + t("Delete your inventory now?"),
                t("Delete my inventory")):
            return
        try:
            connection = db_mod.connect(self.cfg.db_path)
            try:
                saved = reset.backup_before_deleting(self.cfg, connection)
                held = db_mod.holdings_counts(connection)
                removed = db_mod.delete_holdings(connection)
            finally:
                connection.close()
        except Exception as exc:  # noqa: BLE001 - said, not raised into Qt
            QMessageBox.warning(self, t("Nothing deleted"), plain(t(
                "The inventory could not be deleted:\n{error}", error=str(exc))))
            return
        if saved is None:
            where = t("There was nothing to back up.")
        elif saved[1]:
            where = t("The backup is in the trash as {name}. To use it, drag it "
                      "out of the trash into your home folder first.",
                      name=saved[0].name)
        else:
            where = t("The trash was not available; the backup is at\n{path}",
                      path=saved[0])
        QMessageBox.information(
            self, t("Inventory deleted"),
            plain(t("Deleted {holdings}, and {imports} import(s) from the "
                    "history.\n\n{where}\n\nThe tracker starts again now.",
                    holdings=holdings_phrase(held, mastery=True),
                    imports=removed['imports'], where=where)))
        self._restart()

    def _delete_everything(self):
        """Discard every file the tracker wrote and start it again."""
        from ui import reset

        if self.update_job.running:
            QMessageBox.information(
                self, t("Update running"),
                t("The game data is being updated. Wait until it has finished, "
                  "then delete."))
            return
        if not self._confirm(
                t("Delete everything?"),
                t("This deletes your inventory and mastery, the import history, "
                "all settings (hotkey, reward regions, theme), the downloaded "
                "game data, the saved profile, the log files, the diagnostic "
                "reports, the prices and the riven history. The riven "
                "history cannot be downloaded again: the source only offers "
                "the current week.\n\n"
                "The files go to the trash. Recordings and screenshots in your "
                "own folders stay, and so does the program itself.\n\nThe "
                "tracker then starts again as on its first launch.")
                + "\n\n" + t("Delete everything now?"),
                t("Delete everything")):
            return
        window = self.window()
        # The rotation would go on writing prices; the restart starts it again.
        self.rotation.stop()
        self.rotation.wait()
        # Nothing may write a file back once it is gone: the window stores its
        # size when it is moved or closed.
        if hasattr(window, "remember_geometry"):
            window.remember_geometry = False
        try:
            reset.delete_everything(self.cfg)
        except Exception as exc:  # noqa: BLE001 - said, not raised into Qt
            QMessageBox.warning(
                self, t("Not everything was deleted"),
                plain(t("{error}\n\nThe tracker starts again now with what is left.",
                        error=str(exc))))
        self._restart()

    def _restart(self):
        """Replaced in the tests; the real one does not return."""
        from ui import reset

        reset.restart()
