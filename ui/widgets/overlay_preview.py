"""The preview of the reward overlay on the Overlays page.

A made-up reward screen (4 plain cards with invented names, the left half bright,
the right half dark) with the real overlay drawing on it: `drawing.draw_rewards`
with the lines of `overlay_lines`, so nothing about the look is drawn a second
way. Only the part of the screen the overlay uses is shown.
"""
from __future__ import annotations

from PySide6.QtCore import QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QPainter
from PySide6.QtWidgets import QSizePolicy, QWidget

from ui import theme
from ui.overlay import drawing
from ui.widgets.reward_card import line_leaders, overlay_ahead, overlay_lines
from wft.i18n import N_, shown
from wft.market.reward_prices import PRICED, RewardPrice
from wft.relic import regions, score

#: The part of the game window shown, (x, y, w, h) as fractions of it: from above
#: "TAKE THIS" to below a box of 5 lines, the 4 cards and a little beside them.
CROP = (0.236, 0.150, 0.528, 0.545)
#: Height by width of the preview (the game window is 16:9).
ASPECT = CROP[3] * 9 / (CROP[2] * 16)

#: The made-up cards, left to right: name, platinum, ducats, mastered, held,
#: vaulted.
CARDS = (
    (N_("Example Prime Blueprint"), 18, 15, True, 1, True),
    (N_("Sample Prime Barrel"), 6, 100, False, 0, False),
    (N_("Practice Prime Systems"), 4, 45, True, 2, False),
    (N_("Test Prime Receiver"), 9, 45, False, 0, False),
)
#: The card with the frame, and the one with the tick.
BEST, PICKED = 1, 2

#: The made-up screen under the overlay: (background, card, name) per half.
BRIGHT = ("#dedbd2", "#f4f2ec", "#2a2a2a")
DARK = ("#12141a", "#2a2f3b", "#e8e8e8")


def sample() -> tuple[list, list]:
    """(lines, ahead) of the made-up cards, as the overlay gets them."""
    rewards, prices = [], {}
    for position, (name, platinum, ducats, mastered, held,
                   vaulted) in enumerate(CARDS, 1):
        unique = f"/Preview/{position}"
        rewards.append(score.Reward(
            position=position, raw_text=name, part_unique=unique, name=name,
            item_name=name, ducats=ducats, item_mastered=mastered,
            owned_count=held, set_owned=3, set_total=4,
            reach="farmable", active_relics=0 if vaulted else 3,
            tier=score.Tier.OWNED if held else score.Tier.MISSING_FARMABLE))
        prices[unique] = RewardPrice(PRICED, platinum)
    leads = line_leaders(rewards, prices)
    return ([overlay_lines(reward, prices) for reward in rewards],
            [overlay_ahead(reward, prices, leads[reward.position])
             for reward in rewards])


def paint_sample(painter: QPainter, width: int, look: dict) -> None:
    """Paint the preview, `width` pixels wide, in the colours of `look`."""
    height = round(width * ASPECT)
    screen = QRect(0, 0, round(width / CROP[2]), round(width / CROP[2] * 9 / 16))
    tiles = [regions.tile(index, len(CARDS)).as_tuple() for index in range(len(CARDS))]
    painter.save()
    painter.setClipRect(0, 0, width, height)
    painter.setRenderHint(QPainter.Antialiasing)
    half = width // 2
    painter.fillRect(0, 0, half, height, QColor(BRIGHT[0]))
    painter.fillRect(half, 0, width - half, height, QColor(DARK[0]))
    painter.translate(-round(CROP[0] * screen.width()), -round(CROP[1] * screen.height()))
    font = QFont()
    font.setPixelSize(max(6, round(screen.height() * 0.018)))
    painter.setFont(font)
    for index, (tx, ty, tw, th) in enumerate(tiles):
        _ground, card, ink = BRIGHT if index < len(CARDS) // 2 else DARK
        rect = QRectF(tx * screen.width(), ty * screen.height(),
                      tw * screen.width(), th * screen.height())
        painter.fillRect(rect.adjusted(1, 0, -1, 0), QColor(card))
        painter.setPen(QColor(ink))
        painter.drawText(rect.adjusted(4, rect.height() * 0.55, -4, -2),
                         Qt.AlignCenter | Qt.TextWordWrap, shown(CARDS[index][0]))
    lines, ahead = sample()
    drawing.draw_rewards(painter, screen, tiles, BEST, None, lines, PICKED, look,
                         ahead=ahead)
    painter.restore()


class OverlayPreview(QWidget):
    """The preview as a widget: as wide as it gets, up to a limit, its height
    following the width."""

    def __init__(self, look: dict, parent=None):
        super().__init__(parent)
        self.look = dict(look)
        self.setMinimumWidth(theme.px(12))
        self.setMaximumWidth(theme.px(64))
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setFixedHeight(round(self.minimumWidth() * ASPECT))

    def set_look(self, look: dict) -> None:
        self.look = dict(look)
        self.update()

    def sizeHint(self) -> QSize:  # noqa: N802 - Qt override
        return QSize(self.maximumWidth(), self.height())

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt override
        super().resizeEvent(event)
        height = round(self.width() * ASPECT)
        if height != self.height():
            self.setFixedHeight(height)

    def paintEvent(self, _event) -> None:  # noqa: N802 - Qt override
        painter = QPainter(self)
        # Narrower than this the lines of the drawing run into each other (the
        # letters have a smallest size), so it is scaled down as a whole.
        width = max(self.width(), theme.px(24))
        painter.scale(self.width() / width, self.width() / width)
        paint_sample(painter, width, self.look)
        painter.end()
