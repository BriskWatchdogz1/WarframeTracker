"""A button whose label breaks into lines where its place is narrow.

Qt draws a button's label on one line, so a heading that is a button ("Spare
parts — 4580 ducats from ...") holds its page wider than a narrow window, and
whatever stands at the right of the page goes out of sight.
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (
    QPushButton, QSizePolicy, QStyle, QStyleOptionButton)

from ui import theme


class WrapButton(QPushButton):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self._full = text
        # A button's own policy never goes below its whole label.
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

    def setText(self, text: str) -> None:  # noqa: N802 - Qt override
        self._full = text
        super().setText(text)
        self._break()

    def _wide(self, text: str) -> int:
        """The width of a label as the button itself measures it."""
        return self.fontMetrics().size(Qt.TextShowMnemonic, text).width()

    def _around(self) -> int:
        """The width the button takes beside its label: what the style adds to
        the whole label on one line, so it is the same however the label is
        broken just now.

        It was the button's own hint less the widest line of the moment. That
        came out a pixel apart by how the label was broken (two ways of
        measuring a line), and in a style that keeps a button at least 80
        pixels wide it grew as the lines got short. At a width just between,
        each break undid the one before, without end."""
        option = QStyleOptionButton()
        self.initStyleOption(option)
        label = self.fontMetrics().size(Qt.TextShowMnemonic, self._full)
        if not self.icon().isNull():
            label.setWidth(label.width() + self.iconSize().width() + 4)
        whole = self.style().sizeFromContents(
            QStyle.CT_PushButton, option, label, self)
        return max(0, whole.width() - label.width())

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        return QSize(self._around() + self._wide(self._full),
                     super().sizeHint().height())

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        # Never narrower than its longest word, which does not break; a short
        # label is never held wider than it is.
        word = max(self._wide(w) for w in self._full.split(" "))
        least = max(theme.px(6), self._around() + word)
        return QSize(min(least, self.sizeHint().width()),
                     super().minimumSizeHint().height())

    def resizeEvent(self, event):  # noqa: N802 - Qt override
        super().resizeEvent(event)
        self._break()

    def _break(self) -> None:
        room = self.width() - self._around()
        lines = [""]
        for word in self._full.split(" "):
            longer = f"{lines[-1]} {word}".strip()
            if lines[-1] and self._wide(longer) > room:
                lines.append(word)
            else:
                lines[-1] = longer
        text = "\n".join(lines)
        if text != self.text():
            super().setText(text)
            self.updateGeometry()
