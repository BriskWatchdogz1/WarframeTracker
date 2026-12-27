"""A check box whose label breaks into lines where the pane is narrow.

Qt draws a check box's label on one line however long it is, so a sentence
beside a box keeps everything around it that wide: in a narrow window the
detail pane of the Collection was cut off at the right.
"""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import (QCheckBox, QSizePolicy, QStyle,
                               QStyleOptionButton)

from ui import theme


class WrapCheckBox(QCheckBox):
    def __init__(self, text: str, parent=None):
        super().__init__(text, parent)
        self._full = text
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

    def _around(self) -> int:
        """The width the box and its gap take beside the label."""
        option = QStyleOptionButton()
        self.initStyleOption(option)
        style = self.style()
        return (style.pixelMetric(QStyle.PM_IndicatorWidth, option, self)
                + style.pixelMetric(QStyle.PM_CheckBoxLabelSpacing, option, self)
                + theme.px(0.6))

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        hint = super().sizeHint()
        return QSize(self._around()
                     + self.fontMetrics().horizontalAdvance(self._full),
                     hint.height())

    def minimumSizeHint(self) -> QSize:  # noqa: N802 - Qt override
        return QSize(theme.px(10), super().minimumSizeHint().height())

    def resizeEvent(self, event):  # noqa: N802 - Qt override
        super().resizeEvent(event)
        room = self.width() - self._around()
        metrics = self.fontMetrics()
        lines = [""]
        for word in self._full.split(" "):
            longer = f"{lines[-1]} {word}".strip()
            if lines[-1] and metrics.horizontalAdvance(longer) > room:
                lines.append(word)
            else:
                lines[-1] = longer
        text = "\n".join(lines)
        if text != self.text():
            self.setText(text)
            self.updateGeometry()
