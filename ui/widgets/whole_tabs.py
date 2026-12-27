"""A tab bar that shows a tab whole or not at all.

In a narrow window, or at a large text size, the tabs do not fit side by side.
Qt puts two arrows at the right and draws the tab under them cut in the middle
of its word. Here that tab is not drawn: the arrows bring it in, whole.
"""
from __future__ import annotations

from PySide6.QtWidgets import (QStyle, QStyleOptionTab, QStylePainter,
                               QTabBar, QToolButton)


class WholeTabBar(QTabBar):
    def shown_width(self) -> int:
        """Where the tabs end: the left edge of the arrows, when they show."""
        arrows = [button.x() for button in self.findChildren(QToolButton)
                  if button.isVisible()]
        return min(arrows, default=self.width())

    def whole(self, index: int) -> bool:
        rect = self.tabRect(index)
        return rect.left() >= 0 and rect.right() < self.shown_width()

    def paintEvent(self, _event) -> None:  # noqa: N802 - Qt override
        painter = QStylePainter(self)
        option = QStyleOptionTab()
        # The chosen one last: it is drawn over its neighbours' edges.
        order = sorted(range(self.count()), key=lambda i: i == self.currentIndex())
        for index in order:
            if self.whole(index):
                self.initStyleOption(option, index)
                painter.drawControl(QStyle.CE_TabBarTab, option)
