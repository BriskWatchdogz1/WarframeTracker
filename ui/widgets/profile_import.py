"""Mastery from the account's own profile page, as a card of its own.

It lived on the Inventory page next to marking a single item by hand, which
put the one bulk import that is not a scan on a different page from every
other import.

With an account id set, the tool fetches the profile itself, once a day
(`ui.scheduler`, `ui.workers.profile_fetch`, `wft.profile.fetch`), and this
card shows when, what came back and when the next one is due. A reload button
fetches now, without a lock but with a warning once 5 requests lie inside 24
hours. Copying the address and loading a file the user saved stay as the second
way in. Fetching is kept slow and rare because a dozen requests in some
minutes once got an address flagged, and Warframe then refused the game's
own login.
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtWidgets import (
    QApplication, QFrame, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QStyle, QVBoxLayout,
)

from ui import scheduler, file_dialogs, settings_io, theme
from ui.widgets.filter_chips import FieldRow
from ui.widgets.wrap_button import WrapButton
from ui.widgets.wrap_check import WrapCheckBox
from ui.workers import profile_fetch
from wft.data import db as dbq
from wft.i18n import dated, error_text, shown, t
from wft.profile import fetch


class _Address(QLabel):
    """The profile's address: one line where there is room, else broken into
    lines anywhere (it has no spaces). `text` stays the address as it is, and
    "Copy address" copies that. Marked with the mouse in a card too narrow for
    it, the copy carries the line breaks; a browser's address bar drops them."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._full = ""

    def setText(self, text: str) -> None:  # noqa: N802 - Qt override
        self._full = text
        self._break()

    def text(self) -> str:
        return self._full

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        self.ensurePolished()
        metrics = self.fontMetrics()
        return QSize(metrics.horizontalAdvance(self._full) + 1,
                     super().sizeHint().height())

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        return QSize(0, super().minimumSizeHint().height())

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._break()

    def _break(self) -> None:
        metrics = self.fontMetrics()
        room = self.contentsRect().width() - 1
        lines = [""]
        for letter in self._full:
            if lines[-1] and metrics.horizontalAdvance(lines[-1] + letter) > room:
                lines.append(letter)
            else:
                lines[-1] += letter
        broken = "\n".join(lines)
        if broken != super().text():
            super().setText(broken)
            self.updateGeometry()


class ProfileImport(QFrame):
    """Account id, the address to open, and the saved file to read back."""

    imported = Signal()

    def __init__(self, cfg, connection, parent=None, fetcher=None):
        super().__init__(parent)
        self.cfg = cfg
        self.conn = connection
        self.fetcher = fetcher or profile_fetch.shared(cfg)
        self.setObjectName("Card")
        self._pending = None
        self._build_ui()
        self.fetcher.started.connect(self._sync_busy)
        self.fetcher.finished.connect(self._fetched)
        self.refresh_state()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(*theme.card_margins())
        layout.setSpacing(theme.px(0.7))

        header = QLabel(t("Mastery from your Warframe profile"))
        header.setObjectName("CardHeading")
        layout.addWidget(header)

        # Everything levelled and sold before this tool existed leaves nothing
        # on screen to read, and for an account of any age that is most of the
        # collection. The profile carries the affinity earned on every item the
        # account has ever levelled, sold or not, keyed by the same identifier
        # this database uses.
        what = QLabel(t("Marks everything this account has ever levelled to its "
                        "rank cap, including items levelled and sold long ago. "
                        "A scan cannot see those — nothing about them is on "
                        "screen. With your account id in and the switch below on, "
                        "the tool fetches your profile by itself, once a day."))
        what.setWordWrap(True)
        what.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(what)

        self.account_edit = QLineEdit(
            str(self.cfg.get("profile.account_id", "") or ""))
        self.account_edit.setPlaceholderText(t("Account id — 24 hex characters"))
        self.account_edit.textChanged.connect(self._update_profile_url)
        self.account_edit.editingFinished.connect(self._save_account_id)
        copy_btn = WrapButton(t("Copy address"))
        copy_btn.clicked.connect(self._copy_profile_url)
        load_btn = WrapButton(t("Load saved profile..."))
        load_btn.clicked.connect(self._load_mastery)
        layout.addWidget(FieldRow(self.account_edit, copy_btn, load_btn,
                                  least=theme.px(16), shares=(3, 1, 1)))
        # What a button has to say, directly under the buttons: at the end of
        # the card it stood below the instructions and, in a window 900 pixels
        # high, below the edge of the window, so the press seemed to do nothing.
        self.profile_notice = QLabel()
        self.profile_notice.setWordWrap(True)
        self.profile_notice.setStyleSheet(f"color: {theme.WARN};")
        self.profile_notice.hide()
        layout.addWidget(self.profile_notice)

        auto_row = QHBoxLayout()
        self.auto_box = WrapCheckBox(t("Fetch my profile once a day"))
        self.auto_box.setChecked(bool(self.cfg.get("profile.auto_fetch", True)))
        self.auto_box.toggled.connect(self._set_auto)
        self.reload_btn = QPushButton()
        self.reload_btn.setIcon(self.style().standardIcon(
            QStyle.StandardPixmap.SP_BrowserReload))
        self.reload_btn.setToolTip(t("Fetch my profile now"))
        self.reload_btn.setAccessibleName(t("Fetch my profile now"))
        self.reload_btn.clicked.connect(self._reload)
        auto_row.addWidget(self.auto_box)
        auto_row.addStretch(1)
        auto_row.addWidget(self.reload_btn)
        layout.addLayout(auto_row)

        self.state_label = QLabel("")
        self.state_label.setTextFormat(Qt.PlainText)
        self.state_label.setWordWrap(True)
        self.state_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(self.state_label)

        self.warning_label = QLabel("")
        self.warning_label.setWordWrap(True)
        self.warning_label.setStyleSheet(f"color: {theme.WARN};")
        self.warning_label.hide()
        layout.addWidget(self.warning_label)

        review_row = QHBoxLayout()
        self.review_btn = QPushButton(t("Review..."))
        self.review_btn.setObjectName("Primary")
        self.review_btn.clicked.connect(self._review)
        self.review_btn.hide()
        review_row.addWidget(self.review_btn)
        review_row.addStretch(1)
        layout.addLayout(review_row)

        self.profile_url_label = _Address()
        self.profile_url_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.profile_url_label.setStyleSheet(f"color: {theme.TEXT_DIM}; font-family: monospace;")
        layout.addWidget(self.profile_url_label)

        # The id has to come from the browser once; everything after it is
        # done here. "Copy address" and "Load saved profile..." are the way
        # in when the server refuses the tool's own request.
        self.profile_feedback = QLabel(t(
            "Find your id once: log in at warframe.com, press F12, open "
            "Storage (Firefox) or Application (Chrome), then Cookies, "
            "https://www.warframe.com, select the cookie \"user-info\" and "
            "copy \"user_id\" from its parsed value into the field above. "
            "If the server ever refuses the tool, copy the address, open it "
            "in your browser, save the page as a file and load it here."))
        self.profile_feedback.setTextFormat(Qt.PlainText)
        self.profile_feedback.setWordWrap(True)
        self.profile_feedback.setStyleSheet(f"color: {theme.TEXT_DIM};")
        layout.addWidget(self.profile_feedback)
        self._update_profile_url()

    # --- the account id and the switch ---------------------------------------

    def _update_profile_url(self):
        from wft.profile import mastery as profile_mod

        account_id = self.account_edit.text().strip()
        self._say()
        self.profile_url_label.setText(
            profile_mod.profile_url(account_id) if account_id else "")

    def _save_account_id(self) -> bool:
        """Store the id as soon as it is valid, not only after a file was loaded.
        An emptied field removes the stored one; other text leaves it alone."""
        account_id = self.account_edit.text().strip().lower()
        if account_id and not fetch.valid_id(account_id):
            self.refresh_state()
            return False
        if account_id != str(self.cfg.get("profile.account_id", "") or ""):
            settings_io.set_value("profile", "account_id", account_id)
            self.cfg.override("profile.account_id", account_id)
        self.refresh_state()
        return bool(account_id)

    def _say(self, text: str = "", warn: bool = False) -> None:
        """What the last action of the card has to say; "" takes it away."""
        self.profile_notice.setText(text)
        self.profile_notice.setStyleSheet(
            f"color: {theme.WARN if warn else theme.TEXT};")
        self.profile_notice.setVisible(bool(text))

    def _set_auto(self, on: bool):
        self._say()
        settings_io.set_value("profile", "auto_fetch", bool(on))
        self.cfg.override("profile.auto_fetch", bool(on))
        self.refresh_state()

    # --- what the card says --------------------------------------------------

    @staticmethod
    def _local(text_or_dt) -> str:
        moment = fetch.parse_stamp(text_or_dt) if isinstance(text_or_dt, str) \
            else text_or_dt
        return dated(moment.astimezone(), time=True)

    def refresh_state(self):
        """Read the log and write the card's lines. Everything comes from the database."""
        # The fetcher's clock, not a second one: the 24 hours the warning
        # counts are the same 24 hours the fetcher stamps its requests in.
        now = self.fetcher.clock()
        have_id = fetch.valid_id(self.cfg.get("profile.account_id", ""))
        lines = []
        try:
            last = fetch.last(self.conn)
            recent = fetch.count_recent(self.conn, now)
            pending = fetch.pending_review(self.conn, self.cfg)
        except Exception:  # noqa: BLE001 - a database that cannot say is shown as empty
            last, recent, pending = None, 0, None

        if last is None:
            lines.append(t("Not fetched yet."))
        else:
            how = t("automatic") if last["kind"] == "auto" else t("reload")
            code = (f"HTTP {last['status']}" if last["status"] is not None
                    else t("no answer"))
            lines.append(t("Last fetch {time} ({how}): {code} — {detail}",
                           time=self._local(last['at']), how=how, code=code,
                           detail=fetch.recall(last['detail'])))
        path = fetch.profile_path(self.cfg)
        if path.is_file():
            lines.append(t("Kept copy: {path}", path=path))
        if not have_id:
            lines.append(t("Enter your account id to fetch automatically."))
        elif not self.auto_box.isChecked():
            lines.append(t("Automatic fetching is off."))
        else:
            when = fetch.next_due(self.conn) if last is not None else None
            lines.append(
                t("Next automatic fetch: within {minutes} minutes",
                  minutes=scheduler.EVERY_MS // 60_000)
                if when is None or when <= now else
                t("Next automatic fetch: after {time}", time=self._local(when)))
        self.state_label.setText("\n".join(lines))

        if recent >= fetch.WARN_COUNT:
            self.warning_label.setText(t(
                "{count} requests in the last 24 hours. Many requests in a "
                "short time have already made Warframe's server lock an address "
                "out of the game's login. Wait before fetching again.",
                count=recent))
            self.warning_label.show()
        else:
            self.warning_label.hide()

        self._pending = pending
        self.review_btn.setVisible(pending is not None)
        self._sync_busy()

    def _sync_busy(self):
        busy = self.fetcher.busy
        self.reload_btn.setEnabled(
            not busy and fetch.valid_id(self.cfg.get("profile.account_id", "")))
        if busy:
            self.reload_btn.setToolTip(t("Fetching your profile..."))
        else:
            self.reload_btn.setToolTip(t("Fetch my profile now"))

    # --- fetching ------------------------------------------------------------

    def _reload(self):
        self._say()
        if not self._save_account_id():
            self.state_label.setText(t("Enter a valid account id first "
                                       "(24 hex characters)."))
            return
        self.fetcher.start("manual")

    def _fetched(self, result):
        self.refresh_state()
        if result["kind"] in ("applied", "nothing"):
            self.imported.emit()

    def _review(self):
        from ui.widgets.mastery_import import MasteryImport

        self._say()
        found = self._pending
        if found is None:
            return
        if MasteryImport(self.conn, found, self,
                         names=dbq.game_names(self.cfg, self.conn)).exec():
            dbq.note_mastery_import(self.conn)
            self.imported.emit()
        self.refresh_state()

    # --- the second way in ---------------------------------------------------

    def _copy_profile_url(self):
        text = self.profile_url_label.text()
        if not text:
            self._say(t("Enter your account id first."), warn=True)
            return
        if not fetch.valid_id(self.account_edit.text()):
            # An address with a wrong id in it leads to an error page of the
            # game's server, which says nothing about the id.
            self._say(t(
                "That is not an account id: it has 24 characters, only the "
                "digits 0 to 9 and the letters a to f."), warn=True)
            return
        QApplication.clipboard().setText(text)
        self._say(t("Address copied. Open it in a browser, save what it shows "
                    "as a file, then load that file here."))

    def _load_mastery(self):
        from ui.widgets.mastery_import import MasteryImport
        from wft.profile import mastery as profile_mod

        self._say()
        path = file_dialogs.open_file(
            self, t("The profile page you saved"), "",
            t("Profile data (*.json *.txt *.html);;All files (*)"))
        if not path:
            return

        try:
            entries = profile_mod.load(path)
        except ValueError as exc:
            self._say(shown(error_text(exc)), warn=True)
            return

        found = profile_mod.resolve(self.conn, entries)
        self._save_account_id()

        if not found["mastered"]:
            dbq.note_mastery_import(self.conn)
            self._say(t(
                "{count} item(s) in the profile, nothing new — {already} already "
                "marked, {short} not yet at their rank cap.", count=len(entries),
                already=found['already'], short=found['short']))
            self.imported.emit()
            return

        if MasteryImport(self.conn, found, self,
                         names=dbq.game_names(self.cfg, self.conn)).exec():
            dbq.note_mastery_import(self.conn)
            self.imported.emit()
        done, total = dbq.mastered_count(self.conn)
        self._say(t(
            "{done} of {total} tracked items are marked as mastered.",
            done=done, total=total))
        self.refresh_state()
