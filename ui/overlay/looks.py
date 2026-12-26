"""The colours of the reward overlay, worked out from the configuration.

Tracker side only. The helper process draws with the colours it is sent and
does not import this module: it needs `ui.theme`, whose import writes a glyph
cache and which the helper (on xcb, without the tracker's themes) must not
load. `ui.theme` is therefore imported inside the functions, never at the top.

`[overlay] colours` is one of "red-green", "blue-orange", the name of an app
theme that reads well on a light picture, or "custom" (then one
`[overlay] custom_<part>` per part of `drawing.DEFAULT_LOOK`). One function,
`look_from_config`, turns that into one "#rrggbb" per part; the Overlays page,
its preview, its test button, the real overlay and the cards of the Rewards page
all call it.
"""
from __future__ import annotations

from PySide6.QtGui import QColor

from ui.overlay import drawing

def _preset(frame: str, text: str) -> dict[str, str]:
    """The look of a preset: its frame, and its text colour for "TAKE THIS",
    the best values and the tick; the other lines and the box as they are."""
    return {**drawing.DEFAULT_LOOK, "frame": frame, "take": text, "best": text,
            "tick": text}


#: The two fixed presets: the first sketch, and the colour-blind safe pair
#: (Okabe-Ito orange and sky blue, on the blue-yellow axis red-green colour
#: blindness keeps).
FIXED = {
    "red-green": _preset("#ff2a2a", "#3ddc6b"),
    "blue-orange": _preset("#e69f00", "#56b4e9"),
}
CUSTOM = "custom"
#: The least contrast of the text over the dark box on a white ground (WCAG, large text).
MIN_CONTRAST = 3.0


def contrast_between(text: str, ground) -> float:
    """The WCAG contrast of the colour `text` over the (r, g, b) `ground`."""
    colour = QColor(text)
    lt = drawing.luminance((colour.red(), colour.green(), colour.blue()))
    lb = drawing.luminance(ground)
    return (max(lt, lb) + 0.05) / (min(lt, lb) + 0.05)


def contrast(text: str, ground: int = 255, box: str | None = None) -> float:
    """The WCAG contrast of the colour `text` over the overlay's box (in the
    colour `box`, the default one without it), which lies over a grey `ground`
    (255: the lightest picture, 0: the darkest)."""
    under = QColor(box or drawing.DEFAULT_LOOK["box"])
    alpha = drawing.BOX_RGBA[3] / 255
    return contrast_between(text, [alpha * c + (1 - alpha) * ground for c in
                                   (under.red(), under.green(), under.blue())])


#: How far each of red, green and blue may lie from the colour of the other
#: lines before the colour for the best value counts as its own.
PLAIN_NEAR = 48


def like_plain(text: str, plain: str = drawing.PLAIN_COLOUR) -> bool:
    """Whether the colour `text` is so close to the colour of the other lines
    that the best value of a line would not stand out from them."""
    colour, other = QColor(text), QColor(plain)
    return all(abs(a - b) <= PLAIN_NEAR for a, b in (
        (colour.red(), other.red()), (colour.green(), other.green()),
        (colour.blue(), other.blue())))


def warnings(look: dict, card: str | None = None) -> dict[str, str]:
    """What is hard to see in a look, per part: "light" ("TAKE THIS" on a light
    picture), "box" (lines on their box, over the lightest or the darkest
    picture), "plain" (the best value looks like the other lines) or "page"
    (the best value on the cards of the Rewards page, whose ground is `card`)."""
    found: dict[str, str] = {}
    if contrast(look["take"]) < MIN_CONTRAST:
        found["take"] = "light"
    for part in ("best", "lines"):
        if min(contrast(look[part], ground, look["box"])
               for ground in (0, 255)) < MIN_CONTRAST:
            found[part] = "box"
    if "best" not in found and like_plain(look["best"], look["lines"]):
        found["best"] = "plain"
    if "best" not in found and card:
        ground = QColor(card)
        if contrast_between(look["best"], (ground.red(), ground.green(),
                                           ground.blue())) < MIN_CONTRAST:
            found["best"] = "page"
    return found


def theme_presets() -> dict[str, dict[str, str]]:
    """One preset per app theme whose "good" colour reads well on a light
    picture: frame = the theme's accent, text = its good colour."""
    from ui import theme

    return {name: _preset(palette["accent"], palette["good"])
            for name, palette in theme.THEMES.items()
            if contrast(palette["good"]) >= MIN_CONTRAST}


def presets() -> dict[str, dict[str, str]]:
    """Every preset by its config name, the fixed ones first."""
    return {**FIXED, **theme_presets()}


def valid_hex(value) -> str | None:
    """`value` as lowercase "#rrggbb", or None if it is not such a colour."""
    text = str(value).strip() if value is not None else ""
    if len(text) != 7 or not text.startswith("#"):
        return None
    colour = QColor(text)
    return colour.name() if colour.isValid() else None


#: The parts that `[overlay] custom_text` colours when they have no key of their
#: own: a configuration from before there was one key per part.
TEXT_PARTS = ("take", "best", "tick")


#: Every key of `[overlay]` that holds a custom colour.
CUSTOM_KEYS = ("custom_text", *(f"custom_{part}" for part in drawing.DEFAULT_LOOK))


def custom_from_config(cfg) -> dict:
    """The saved custom colours, `[overlay] custom_<part>`, as one "#rrggbb" per
    part, whatever `colours` says. A part of `TEXT_PARTS` without a valid key
    takes `custom_text`; anything else without one reads as red-green. The
    page's fields show this, the overlay draws with it."""
    text = valid_hex(cfg.get("overlay.custom_text"))
    return drawing.merge_look({
        part: (valid_hex(cfg.get(f"overlay.custom_{part}"))
               or (text if part in TEXT_PARTS else None))
        for part in drawing.DEFAULT_LOOK})


def look_from_config(cfg) -> dict:
    """The look `[overlay] colours` (and the custom colours) ask for, as one
    "#rrggbb" per part; anything unknown or invalid reads as red-green."""
    name = cfg.get("overlay.colours")
    if name == CUSTOM:
        return custom_from_config(cfg)
    return drawing.merge_look(presets().get(name))
