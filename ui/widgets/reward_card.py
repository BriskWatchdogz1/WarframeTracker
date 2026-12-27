"""One reward card for the relic panel.

Deliberately minimal: a big position number, the item name, and at most three
badges. No scores, no percentages, no buttons on
the card itself — colour carries the message, the recommendation gets a heavy
border. Has to be readable from a few metres away on a 4K screen, so every
font size here is large by normal desktop standards on purpose.
"""
from __future__ import annotations

from ui import theme
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
)

from wft.i18n import shown, t, tn
from wft.market import reward_prices
from wft.relic.score import (DUCAT_THRESHOLD, Reward, Tier, is_forma,
                             looks_like_forma)

def _badge_colour(key: str) -> str:
    """The colour for one badge, asked of the theme at paint time.

    A table of hex values written next to the class was a table of the Orokin
    theme's colours under another name: switching to Light left "4/4" in a
    pale green on white. Asked rather than stored, because the theme's globals
    are rebound when it changes and a dictionary built at import time is not.
    """
    return {
        "text": theme.TEXT, "bad": theme.BAD, "warn": theme.WARN,
        "good": theme.GOOD, "vaulted": theme.VAULTED, "dim": theme.TEXT_DIM,
        "junk": theme.JUNK,
    }.get(key, theme.TEXT)


def mastery_line(reward: Reward) -> tuple[str, str] | None:
    """(text, colour-key) of the mastery fact, or None. One place for the words:
    the card's detail lines and the reward overlay both use it."""
    if reward.item_mastered:
        # Not dimmed. "Already mastered" is the single fact that decides
        # whether a reward is worth taking for anything but ducats, and grey
        # is the colour this card uses for detail nobody has to read.
        return (t("already mastered"), "warn")
    if reward.item_name:
        return (t("not mastered yet"), "good")
    return None


def ducat_line(reward: Reward) -> tuple[str, str] | None:
    """(text, colour-key) of the ducat value, or None. Also the text of the
    ducat badge (`badges_for`), so the three places cannot word it differently."""
    if reward.ducats:
        return (t("{ducats} ducats", ducats=reward.ducats), "dim")
    return None


def chance_line(reward: Reward) -> tuple[str, str] | None:
    """(text, colour-key) of how the part can still be had, or None when no
    relic drops it any more and those held barely do."""
    if reward.own_chance >= 0.05:
        return (t("your relics give ~{chance:.0%}", chance=reward.own_chance),
                "dim")
    if reward.active_relics:
        return (tn("{n} relic still drops it", "{n} relics still drop it",
                   reward.active_relics), "dim")
    return None


def is_vaulted(reward: Reward) -> bool | None:
    """Whether every relic that drops the part is vaulted; None where the vault
    status is not known. A fact about the drop tables, whatever the player
    holds: `reach` asks the other question, whether this player can still get
    it, and counts the relics on the shelf."""
    if reward.part_unique is None or reward.reach == "unknown":
        return None
    return reward.active_relics == 0


def vault_line(reward: Reward) -> tuple[str, str] | None:
    """(text, colour-key) of "vaulted", or None: for a part no relic in the
    drop tables gives any more, owned or not. One place for the word: the
    card's detail lines and the reward overlay both use it."""
    if is_vaulted(reward):
        return (t("vaulted"), "dim")
    return None


def _scarcity(reward: Reward) -> tuple[int, int]:
    """What `chance_line` shows, as something to compare: smaller is rarer.

    The figure as shown and not the one behind it: of two cards that both say
    "~30%" neither is ahead, and of two that the player's relics barely give,
    the one fewer relics still drop is.
    """
    if reward.own_chance >= 0.05:
        return (2, int(format(reward.own_chance, ".0%")[:-1]))
    return (1, reward.active_relics) if reward.active_relics else (0, 0)


def line_leaders(rewards, prices: dict | None) -> dict[int, frozenset[str]]:
    """Which card of one reward screen is ahead in which line, by position:
    "platinum", "ducats", "chance" (the rarest to the player), "mastery" (not
    mastered yet beside a mastered one), "missing" (the part is still wanted
    beside one that is not) and "vaulted" (out of the drop tables beside one
    that is not).

    Only recognised prime parts are compared, and a line is only marked when at
    least two of them have a value and the values differ. Cards that share the
    best value are all marked. The recommendation plays no part.
    """
    parts = [r for r in rewards
             if r.part_unique is not None and not is_forma(r)]
    leads: dict[int, set[str]] = {r.position: set() for r in rewards}

    def compare(kind, values, best):
        """`values` as (reward, value); returns nothing, marks the best."""
        if len({value for _reward, value in values}) < 2:
            return
        top = best(value for _reward, value in values)
        ahead = [reward for reward, value in values if value == top]
        # A card without the line cannot be marked, and marking the next one
        # would call it the best, which it is not.
        if kind == "chance" and not all(chance_line(r) for r in ahead):
            return
        for reward in ahead:
            leads[reward.position].add(kind)

    platinum = [(r, reward_prices.platinum_of(r, prices)) for r in parts]
    compare("platinum", [(r, v) for r, v in platinum if v is not None], max)
    compare("ducats", [(r, r.ducats) for r in parts if r.ducats], max)
    compare("chance", [(r, _scarcity(r)) for r in parts], min)
    compare("mastery", [(r, not r.item_mastered) for r in parts
                        if mastery_line(r)], max)
    compare("missing", [(r, r.is_missing) for r in parts], max)
    compare("vaulted", [(r, is_vaulted(r)) for r in parts
                        if is_vaulted(r) is not None], max)
    return {position: frozenset(kinds) for position, kinds in leads.items()}


def jump_notes(verdict, first: int | None) -> dict[int, str]:
    """What the cards say after a platinum price moved the recommendation away
    from `first`, the position recommended when the reading was first shown, by
    position; empty while it stands there. One place for the words: the overlay
    and the cards of the Rewards page use it."""
    if (first is None or verdict is None or verdict.best is None
            or verdict.best.position == first):
        return {}
    return {first: t("initial selection"),
            verdict.best.position: t("new pick: platinum price")}


def _overlay_rows(reward: Reward,
                  prices: dict | None) -> list[tuple[str, str]]:
    """The overlay's lines under one card as (text, kind): the kind is the one
    `line_leaders` compares, "" for none. The badges are one line, and what is
    compared about it is whether the part is still wanted."""
    ducats = ducat_line(reward)
    rows: list[tuple[str, str]] = []
    if reward.part_unique is not None and reward.tier is not Tier.JUNK:
        mastery = mastery_line(reward)
        rows = [(line[0], kind) for line, kind in
                ((ducats, "ducats"), (mastery, "mastery")) if line]
    # "Not recognised" (the one badge in "bad" of an unmatched card) says
    # nothing over the game.
    badges = [text for text, key in badges_for(reward)
              if not (ducats and text == ducats[0])
              and not (reward.part_unique is None and key == "bad")]
    if badges:
        rows.append(("  ·  ".join(badges), "missing"))
    rows = rows[:3]
    # Last, so that the lines every card has stand at one height.
    vault = vault_line(reward) if reward.tier is not Tier.JUNK else None
    if vault:
        rows.append((vault[0], "vaulted"))
    price = reward_prices.line(reward, prices)
    return ([(shown(price), "platinum")] if price else []) + rows


def overlay_lines(reward: Reward, prices: dict | None = None) -> list[str]:
    """Up to five short lines for the reward overlay, under the card.

    Not a second formulation: the ducat line and the mastery line are the
    card's own (`ducat_line`, `mastery_line`), the next is the card's badges
    (`badges_for`) joined, without the ducat badge that the first line repeats,
    the last is "vaulted" on a part out of the drop tables (`vault_line`).
    A reward that is no prime part gets its badge alone ("FORMA").

    With `prices` the platinum line comes before them, first so that the prices
    of all cards stand at one height.
    """
    return [text for text, _kind in _overlay_rows(reward, prices)]


def overlay_ahead(reward: Reward, prices: dict | None,
                  leads: frozenset[str]) -> list[int]:
    """Which of `overlay_lines` this card is ahead in, as their indexes; `leads`
    is this card's entry of `line_leaders`."""
    return [index for index, (_text, kind)
            in enumerate(_overlay_rows(reward, prices)) if kind in leads]


def details_for(reward: Reward,
                leads: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    """Up to four lines of why, under the name.

    Facts, not scores. "3/4 pieces" is something to act on in four seconds;
    a number out of a hundred is not, which is the rule the badges follow too.

    `leads` is this card's entry of `line_leaders`: those lines get the
    colour-key "best", the colour set for the best value; the mastery
    line keeps its own.
    """
    if reward.part_unique is None or reward.tier is Tier.JUNK:
        return []

    lines: list[tuple[str, str]] = []
    if reward.item_name:
        progress = ("  ·  " + t("{owned}/{total} pieces", owned=reward.set_owned,
                                total=reward.set_total)
                    if reward.set_total else "")
        # What the set is short of, but only on a card that is not it. A
        # duplicate over "3/4 pieces" reads as progress towards that fraction,
        # and it is not: the third Lavos Prime Chassis Blueprint left the set
        # exactly where it was, and the piece it wanted was Systems.
        # Only where the fraction is a to-do. A built or mastered set is not
        # being assembled, so "needs 4 other pieces" under a finished weapon
        # is a shopping list for something nobody is shopping for.
        short = ""
        if (not reward.is_missing and reward.set_missing
                and not reward.item_built and not reward.item_mastered
                and 0 < reward.set_owned < reward.set_total):
            short = "  ·  " + (
                t("needs {part}", part=reward.set_missing[0])
                if len(reward.set_missing) == 1 else
                t("needs {count} other pieces", count=len(reward.set_missing)))
        lines.append((f"{reward.shown_item_name}{progress}{short}", "text"))
    # Said the way it would be said out loud. "Mastery still owed" was
    # accurate and meant nothing to the person reading it in four seconds.
    for kind, line in (("mastery", mastery_line(reward)),
                       ("ducats", ducat_line(reward)),
                       ("chance", chance_line(reward))):
        if line:
            best = kind in leads and kind != "mastery"
            lines.append((line[0], "best" if best else line[1]))
    # "vaulted" shares the line of how the part can still be had: both answer
    # how hard it is to get again, and the card keeps its four lines.
    vault = vault_line(reward)
    if vault:
        chance = chance_line(reward)
        if chance:
            lines.pop()
        text = vault[0] + ("  ·  " + chance[0] if chance else "")
        best = "vaulted" in leads or (chance is not None and "chance" in leads)
        lines.append((text, "best" if best else vault[1]))
    return lines[:4]


def badges_for(reward: Reward) -> list[tuple[str, str]]:
    """Up to three (text, colour-key) badges — the whole vocabulary the panel
    is allowed to show: no scores, no percentages.
    """
    if reward.part_unique is None:
        if looks_like_forma(reward.raw_text):
            return [(t("FORMA"), "junk")]
        return [(t("NOT RECOGNISED"), "bad")]

    if reward.tier is Tier.JUNK:
        return [(t("FORMA"), "junk")]

    badges: list[tuple[str, str]] = []
    if reward.is_missing:
        badges.append((t("MISSING"), "bad"))
        # Completing a set is the one thing worth a badge over the fraction:
        # it is the difference between pieces and a Warframe.
        if reward.completes_set:
            badges.append((t("COMPLETES SET"), "good"))
        elif 0 < reward.set_owned < reward.set_total:
            badges.append((t("{owned}/{total} parts", owned=reward.set_owned,
                             total=reward.set_total), "warn"))
        if reward.reach == "unreachable":
            badges.append((t("NO OTHER SOURCE"), "vaulted"))
        elif reward.reach == "scarce":
            badges.append((t("SCARCE"), "warn"))
    else:
        # How many. "OWNED" over a third copy says the same thing as over a
        # first one, and they are not the same offer.
        if reward.owned_count == 0 and reward.item_built:
            headline = t("BUILT")
        elif reward.owned_count > 1:
            headline = t("OWNED ×{count}", count=reward.owned_count)
        else:
            headline = t("OWNED")
        badges.append((headline, "good"))
        if reward.ducats:
            colour = "good" if reward.ducats >= DUCAT_THRESHOLD else "dim"
            badges.append((ducat_line(reward)[0], colour))

    return badges[:3]


#: The name carries the card. Four cards fill the page for the fifteen seconds
#: this panel exists for, and the decision is read at a glance from across a
#: desk - so the name is set at the size the space allows rather than the size
#: a dense table would want.
def _name_style() -> str:
    return theme.text("display", theme.TEXT, weight=600)

#: The recommendation, as a bar rather than a line of small caps.
def _take_style() -> str:
    return (f"font-size: {theme.size('title'):.3f}em; font-weight: 800; "
            f"color: {theme.BG}; letter-spacing: 3px; "
            f"background: {theme.GOOD}; "
            f"border-radius: {theme.RADIUS['small']}px; padding: {theme.px(0.55)}px 0px;")


class RewardCard(QFrame):
    """A single card. `set_reward` (fresh data) or `set_placeholder` (idle)."""

    #: The user says they took this one.
    taken = Signal(int)

    def __init__(self, position: int, parent=None):
        super().__init__(parent)
        self.position = position
        self.setObjectName("RewardCard")
        # A floor for the height only, in ems: 11em is 293px at 20pt, as the 300
        # it was; 18em (480px) took 180px from the page and the briefing above
        # the cards lost a line. No width floor: an explicit minimum replaces
        # the layout's own, and at 10em the button inside, which needs 261px
        # at 20pt, was squeezed to 235. Without it the card is as narrow as
        # its button and its text allow. The cards are made equal by the row
        # (stretch 1 each, which a box layout divides evenly whatever the
        # hints), not by a number of pixels: they were 305 to 630px wide at
        # 20pt because each took its own text's width.
        self.setMinimumHeight(theme.px(11))
        self.setMaximumHeight(theme.px(42))
        self.setFrameShape(QFrame.NoFrame)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(theme.px(1.2), theme.px(0.95),
                                  theme.px(1.2), theme.px(1.1))
        layout.setSpacing(theme.space("tight") + 1)

        # Number and picture on one line. The game shows four tiles with these
        # icons on them; matching a picture to a picture is faster from three
        # metres than matching a name to a name, which is the same argument as
        # the verdict banner one level down.
        head = QHBoxLayout()
        head.setSpacing(theme.px(0.5))
        self.number_label = QLabel(str(position))
        self.number_label.setStyleSheet(
            theme.text("display", theme.TEXT_FAINT, weight=700))
        head.addWidget(self.number_label)
        head.addStretch(1)
        self.picture = QLabel()
        self.picture.setAlignment(Qt.AlignRight | Qt.AlignTop)
        self.picture.setVisible(False)
        head.addWidget(self.picture)
        layout.addLayout(head)

        self.name_label = QLabel("")
        self.name_label.setTextFormat(Qt.PlainText)
        self.name_label.setWordWrap(True)
        # Big, because the card has the whole page and four seconds of
        # attention. At 1.7em the name was a caption on an empty rectangle.
        self.name_label.setStyleSheet(_name_style())
        layout.addWidget(self.name_label)

        # The empty middle used to say nothing, and the badges alone answer
        # "which" without ever saying why. These are the facts behind the
        # badges, in the order they matter to the decision: what set it feeds
        # and how far along that set is, whether the mastery is still owed,
        # what it is worth in ducats, and whether a relic on hand already
        # drops it.
        #
        # Four lines, not a table. The panel has about four seconds of
        # attention and everything added to it is taken from that.
        self.detail_labels: list[QLabel] = []
        for _ in range(4):
            label = QLabel("")
            label.setWordWrap(True)
            label.setStyleSheet(f"font-size: 1.100em; color: {theme.TEXT_DIM};")
            label.setVisible(False)
            layout.addWidget(label)
            self.detail_labels.append(label)

        # What it sells for, set by `set_price` and again when the market has
        # answered.
        self.price_label = QLabel("")
        self.price_label.setWordWrap(True)
        self.price_label.setVisible(False)
        layout.addWidget(self.price_label)

        # Set when a late price moved the recommendation (`jump_notes`).
        self.note_label = QLabel("")
        self.note_label.setWordWrap(True)
        self.note_label.setVisible(False)
        layout.addWidget(self.note_label)

        layout.addStretch(1)

        self.badge_labels: list[QLabel] = []
        for _ in range(3):
            label = QLabel("")
            label.setStyleSheet("font-size: 1.450em; font-weight: 700;")
            label.setVisible(False)
            layout.addWidget(label)
            self.badge_labels.append(label)

        # No second banner. The page's banner is the answer; repeating it
        # on the card, above a green border that says the same thing again, is
        # one statement wearing three marks. The border and the dimming of the
        # other three are what makes this card the answer's reason.

        # The card is mostly empty space and the thing to do with it was a
        # small numbered button in a row underneath. Recording the pick is the
        # one action on this page, so it goes where the eye already is: on the
        # card, the size of the card.
        self.took_button = QPushButton(t("I took this   ({position})", position=position))
        self.took_button.setCursor(Qt.PointingHandCursor)
        self.took_button.setMinimumHeight(theme.px(3))
        self.took_button.clicked.connect(lambda: self.taken.emit(self.position))
        self.took_button.setVisible(False)
        layout.addWidget(self.took_button)

        self._set_border(theme.BORDER, 1)

    def _set_border(self, color: str, width: int, bg: str | None = None):
        self.setStyleSheet(
            f"#RewardCard {{ background-color: {bg or theme.BG_CARD}; "
            f"border: {width}px solid {color}; "
            f"border-radius: {theme.RADIUS['large']}px; }}")

    def set_placeholder(self):
        self.picture.setVisible(False)
        self.number_label.setText(str(self.position))
        self.name_label.setText("—")
        for label in self.detail_labels:
            label.setVisible(False)
        self.set_price(None)
        self.set_note(None)
        self.took_button.setVisible(False)
        self.name_label.setStyleSheet(theme.text("display", theme.TEXT_FAINT, weight=600))
        for label in self.badge_labels:
            label.setVisible(False)
        self._set_border(theme.BORDER, 1)

    #: How large the icon is on a card, in ems. Big enough to recognise across
    #: a desk, small enough that the name and the badges stay the decision.
    PICTURE_EM = 3.2

    def show_picture(self, connection, reward: Reward, chosen: bool) -> None:
        """Put the item's own icon on the card, if there is one.

        The part's picture where the part has one and the item's otherwise: a
        component often carries a generic blueprint texture, and forty
        identical blueprint icons say nothing.

        Cards that are not the recommendation dim their picture with the rest
        of the card - four icons at equal brightness would undo the hierarchy
        the dimming exists to create.
        """
        from PySide6.QtGui import QPixmap
        from ui.widgets import thumbs

        icon = None
        if reward.part_unique:
            icon = thumbs.icon(connection, "part", reward.part_unique)
        if icon is None and getattr(reward, "item_unique", None):
            icon = thumbs.icon(connection, "item", reward.item_unique)
        if icon is None:
            self.picture.setVisible(False)
            return
        side = theme.px(self.PICTURE_EM)
        pixmap = icon.pixmap(side, side)
        if not chosen:
            faded = QPixmap(pixmap.size())
            faded.fill(Qt.transparent)
            from PySide6.QtGui import QPainter

            painter = QPainter(faded)
            painter.setOpacity(0.38)
            painter.drawPixmap(0, 0, pixmap)
            painter.end()
            pixmap = faded
        self.picture.setPixmap(pixmap)
        self.picture.setVisible(True)

    def set_price(self, text: str | None, best_colour: str | None = None) -> None:
        """The platinum line (`reward_prices.line`), or None for none.

        The frame says which card to take, whatever the price had to do with
        it; `best_colour` is given when this price is the highest on screen and
        only says that. Styled here and not when the card is built, so it
        follows a change of theme.
        """
        self.price_label.setText(shown(text) or "")
        self.price_label.setStyleSheet(
            "font-size: 1.250em; font-weight: 700; "
            f"color: {best_colour or theme.TEXT};")
        self.price_label.setVisible(bool(text))

    def set_note(self, text: str | None) -> None:
        """The line that says where the recommendation moved from or to, or
        None for none."""
        self.note_label.setText(text or "")
        self.note_label.setStyleSheet(theme.text("body", theme.WARN, 600))
        self.note_label.setVisible(bool(text))

    def set_reward(self, reward: Reward, is_best: bool, is_alternative: bool,
                   price: str | None = None,
                   leads: frozenset[str] = frozenset(),
                   best_colour: str | None = None):
        """`best_colour`: the colour of the lines in `leads`."""
        self.number_label.setText(str(reward.position))
        name = reward.shown_name or reward.raw_text or "?"
        self.name_label.setText(name)
        # The recommendation is the bright one. Four names at equal weight
        # meant the green border had to carry the whole answer on its own, and
        # a border is what you notice second - after reading four names to
        # find out which one it is around.
        chosen = is_best or is_alternative
        self.name_label.setStyleSheet(_name_style() if chosen else
                                      theme.text("display", theme.TEXT_DIM,
                                                 weight=600))

        details = details_for(reward, leads)
        for index, label in enumerate(self.detail_labels):
            if index < len(details):
                text, key = details[index]
                label.setText(text)
                colour = (best_colour if key == "best" and best_colour
                          else _badge_colour(key))
                label.setStyleSheet(f"font-size: 1.100em; color: {colour};")
                label.setVisible(True)
            else:
                label.setVisible(False)

        self.set_price(price, best_colour if "platinum" in leads else None)

        badges = badges_for(reward)
        for index, label in enumerate(self.badge_labels):
            if index < len(badges):
                text, key = badges[index]
                label.setText(text)
                label.setStyleSheet(
                    f"font-size: 1.100em; font-weight: 700; color: {_badge_colour(key)};")
                label.setVisible(True)
            else:
                label.setVisible(False)

        self.took_button.setText(t("I took this   ({position})",
                                   position=reward.position))
        self.took_button.setVisible(True)
        if is_best:
            self._set_border(theme.GOOD, 5)
        elif is_alternative:
            self._set_border(theme.WARN, 3)
        else:
            self._set_border(theme.BORDER, 1)

    #: How long a card takes to fade, and how long each one waits behind the
    #: one to its left. Movement only on a change of state, never in a loop,
    #: and short enough that it is felt rather than watched: the fifteen
    #: seconds this panel exists for cannot be spent on an entrance.
    FADE_MS = 150
    STAGGER_MS = 55

    def set_stale(self, stale: bool):
        """Grey out a leftover result the moment a new trigger fires.

        Faded rather than switched. The hard jump read as a redraw - as though
        something had gone wrong - where a fade reads as the answer stepping
        back, which is what it is: the previous verdict is still true and no
        longer current.
        """
        # QLabel and QFrame ignore CSS opacity, so this is a graphics effect.
        from PySide6.QtCore import QEasingCurve, QPropertyAnimation
        from PySide6.QtWidgets import QGraphicsOpacityEffect

        effect = self.graphicsEffect()
        if not isinstance(effect, QGraphicsOpacityEffect):
            effect = QGraphicsOpacityEffect(self)
            effect.setOpacity(1.0)
            self.setGraphicsEffect(effect)

        animation = QPropertyAnimation(effect, b"opacity", self)
        animation.setDuration(self.FADE_MS)
        animation.setStartValue(effect.opacity())
        animation.setEndValue(0.35 if stale else 1.0)
        animation.setEasingCurve(QEasingCurve.OutCubic)
        # Kept on the card: a QPropertyAnimation with no owning reference is
        # collected mid-flight and the card stops halfway.
        self._fade = animation
        animation.start()

    def appear(self, index: int = 0):
        """Fade in when a result arrives, one card behind the next.

        Left to right, which is the order the game draws them and therefore
        the order the eye is already moving in. The verdict banner does not
        wait for this - the answer appears at once, and the reasons arrive
        behind it.
        """
        from PySide6.QtCore import QEasingCurve, QPropertyAnimation
        from PySide6.QtWidgets import QGraphicsOpacityEffect

        effect = QGraphicsOpacityEffect(self)
        effect.setOpacity(0.0)
        self.setGraphicsEffect(effect)
        animation = QPropertyAnimation(effect, b"opacity", self)
        animation.setDuration(self.FADE_MS)
        animation.setStartValue(0.0)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.OutCubic)
        self._fade = animation
        from PySide6.QtCore import QTimer

        # The animation is the call's context: without one, a delay of 0 ms (the
        # first card) still fires after the card is gone, and raises.
        QTimer.singleShot(index * self.STAGGER_MS, animation, animation.start)
