"""The rows of the mod and arcane pages, and the message made from them.

As in `wft.trading`: every view - a table, the message - is made from the same
`Row` list, so a number in one cannot differ from the number in another. The
two prices of a row are `worth.quote` of `Row.price`. Reads only, no Qt.
"""
from __future__ import annotations

import datetime as dt
import sqlite3
from typing import NamedTuple

from wft import trading
from wft.market import upgrades as market
from wft.upgrades import catalogue, holdings, worth
from wft.upgrades.worth import Worth

#: The title of the message (English: it goes to other players).
_TITLES = {
    ("mod", "offer"): "Mods I can give away",
    ("mod", "want"): "Mods I still need",
    ("arcane", "offer"): "Arcanes I can give away",
    ("arcane", "want"): "Arcanes I still need",
}


class Row(NamedTuple):
    """One mod or arcane."""
    unique_name: str
    name: str                # told apart from others of the same name
    kind: str
    max_rank: int
    held: dict               # rank -> count
    spare: dict              # rank -> cards that can be given away
    missing: int             # mods: 1 or 0; arcanes: copies to maximum rank
    price: sqlite3.Row | None     # of `upgrade_prices`, both ranks
    worth: Worth | None      # of the spares; None without any
    special: str | None = None    # see `catalogue.SPECIALS`
    mod_type: str | None = None


def _row(connection: sqlite3.Connection, thing: sqlite3.Row, held: dict,
         steps: list[int], cfg, shadowed: set, held_things) -> Row:
    """A special is shown with what is held. Only the traded ones
    (`catalogue.TRADED_SPECIALS`) have spares, and only ordinary things are
    ever missing."""
    unique, kind, top = thing["unique_name"], thing["kind"], thing["max_rank"]
    ordinary = thing["special"] is None
    traded = thing["special"] in catalogue.TRADED_SPECIALS
    if kind == "mod":
        spare = worth.spare_mods(held) if traded else {}
        missing = int(ordinary and not held)
    else:
        spare = worth.arcane_spare_cards(held, top, steps) if traded else {}
        missing = worth.arcane_missing(held, top, steps) if ordinary else 0
    # A listing stays stored when a thing later turns out to be a special.
    price = (market.stored(connection, unique)
             if thing["special"] in market.PRICED_SPECIALS else None)
    value = None
    if spare and kind == "mod":
        value = worth.mod_worth(spare, top, price, cfg)
    elif spare:
        value = worth.arcane_worth(worth.arcane_copies(spare, steps), top,
                                   price, cfg)
    name = catalogue.display_name(connection, unique, shadowed, held_things)
    return Row(unique, name, kind, top,
               held, spare, missing, price, value, thing["special"],
               thing["mod_type"])


def _rows(connection: sqlite3.Connection, kind: str, cfg,
          wanted=lambda unique_name, special, held: True) -> list[Row]:
    held = holdings.all_held(connection, kind)
    steps = worth.ladder(cfg)
    shadowed = catalogue.shadows(connection)
    rows = [_row(connection, thing, held.get(thing["unique_name"], {}), steps,
                 cfg, shadowed, held.keys())
            for thing in catalogue.all_of(connection, kind)
            if wanted(thing["unique_name"], thing["special"],
                      held.get(thing["unique_name"], {}))]
    return sorted(rows, key=lambda r: (r.name.casefold(), r.unique_name))


def _listed(connection: sqlite3.Connection) -> set[str]:
    return {r[0] for r in connection.execute(
        "SELECT unique_name FROM market_upgrades")}


def collection_rows(connection: sqlite3.Connection, kind: str,
                    cfg=None) -> list[Row]:
    """Every mod or arcane a player can hold, held or not: what
    `catalogue.ALWAYS_SHOWN` names, without the shadows, and whatever else
    something is held of."""
    shadowed = catalogue.shadows(connection)
    return _rows(
        connection, kind, cfg,
        lambda unique, special, held: bool(held) or (
            special in catalogue.ALWAYS_SHOWN and unique not in shadowed))


def one_row(connection: sqlite3.Connection, unique_name: str,
            cfg=None) -> Row | None:
    """The row of one thing as `collection_rows` makes it, or None for a thing
    the catalogue does not have."""
    thing = catalogue.get(connection, unique_name)
    if thing is None:
        return None
    return _row(connection, thing, holdings.held(connection, unique_name),
                worth.ladder(cfg), cfg, catalogue.shadows(connection),
                holdings.all_held(connection, thing["kind"]).keys())


def offer_rows(connection: sqlite3.Connection, kind: str, cfg) -> list[Row]:
    """What can be given away: traded things on the market's list with a
    spare. Cheap ones are in here, see `split_cheap`."""
    listed = _listed(connection)
    return [row for row in _rows(
        connection, kind, cfg,
        lambda unique, special, held:
            special in catalogue.TRADED_SPECIALS and bool(held)
            and unique in listed) if row.spare]


def want_rows(connection: sqlite3.Connection, kind: str, cfg) -> list[Row]:
    """What is missing, of the ordinary things on the market's list: a mod not
    held at all, an arcane below a full stack."""
    listed = _listed(connection)
    return [row for row in _rows(
        connection, kind, cfg,
        lambda unique, special, held: special is None and unique in listed)
        if row.missing]


def split_cheap(rows: list[Row], cfg) -> tuple[list[Row], int]:
    """(rows to list, how many copies were left out as cheaper than the
    minimum).

    A mod is judged per copy: copies whose price is under the minimum leave
    their row, the row's value is that of the rest, and a row with nothing left
    goes. An arcane is judged by what all its spare cards are worth together.
    Nothing is left out unless its prices say so: where one is missing or thin,
    nothing is known about what it is worth.
    """
    limit = worth.min_platinum(cfg)
    kept, left_out = [], 0
    for row in rows:
        listed = _without_cheap(row, limit, cfg)
        if listed is not None:
            kept.append(listed)
        left_out += (sum(row.spare.values())
                     - (sum(listed.spare.values()) if listed else 0))
    return kept, left_out


def _without_cheap(row: Row, limit: int, cfg) -> Row | None:
    """`row` as it is listed under `limit`, or None where nothing of it is."""
    if not limit or not row.spare:
        return row
    if row.kind != "mod":
        value = row.worth
        if (value.thin or any(price is None for _, _, price in value.parts)):
            return row
        # All prices known and still no value: a single copy at the floor.
        return (None if value.platinum is None or value.platinum < limit
                else row)

    def cheap(rank: int) -> bool:
        found = worth.quote(row.price,
                            worth.at_maximum(rank, row.max_rank), cfg)
        return (found.platinum is not None and not found.thin
                and found.platinum < limit)

    spare = {rank: n for rank, n in row.spare.items() if not cheap(rank)}
    if spare == row.spare:
        return row
    if not spare:
        return None
    return row._replace(spare=spare, worth=worth.mod_worth(
        spare, row.max_rank, row.price, cfg))


def total(rows: list[Row]) -> int:
    """The platinum the spares of `rows` are worth, thin prices left out."""
    return sum(row.worth.platinum for row in rows
               if row.worth and not row.worth.thin
               and row.worth.platinum is not None)


# -- words for a value -------------------------------------------------------
def _stacks(count: int, price: int) -> str:
    return (f"{count} full stack{'s' if count > 1 else ''} "
            f"{price}p{' each' if count > 1 else ''}")


def worth_text(value: Worth, stacks=_stacks) -> str:
    """What the parts of a value of spare arcanes are: "1 full stack 95p + 10x
    3p". Parts without a price are left out. `stacks(count, price)` words the
    full stacks; the message is English, a page passes its own words."""
    return " + ".join(
        stacks(count, price) if label == worth.MAX_RANK
        else f"{count}x {price}p"
        for count, label, price in value.parts if price is not None)


# -- the message -------------------------------------------------------------
def _rank(rank: int) -> str:
    return "rank not known" if rank == holdings.UNKNOWN_RANK else f"R{rank}"


def _cards(spare: dict[int, int]) -> list[tuple[int, str]]:
    """(rank, "3x R0") of every rank that has a card to give, highest first."""
    return [(rank, (f"{count}x " if count > 1 else "") + _rank(rank))
            for rank, count in sorted(spare.items(), reverse=True)]


def _offer_line(row: Row, cfg) -> tuple[str, bool]:
    """The line of one spare, and whether it names a price. A thin price is
    not named."""
    if row.kind == "mod":
        parts, priced = [], False
        for rank, text in _cards(row.spare):
            found = worth.quote(row.price,
                                worth.at_maximum(rank, row.max_rank), cfg)
            if found.platinum is not None and not found.thin:
                text += f" ({found.platinum}p)"
                priced = True
            parts.append(text)
        return f"- {row.name}: {', '.join(parts)}", priced
    line = f"- {row.name}: {', '.join(text for _, text in _cards(row.spare))}"
    value = row.worth
    if value is None or value.thin or value.platinum is None:
        return line, False
    return f"{line} ({worth_text(value)})", True


def _want_line(row: Row, cfg) -> tuple[str, bool]:
    """The line of one missing thing, with the unranked price of one copy."""
    line = f"- {row.name}"
    if row.kind == "arcane":
        line += f": {row.missing}x"
    found = worth.quote(row.price, False, cfg)
    if found.platinum is None or found.thin:
        return line, False
    return f"{line} ({found.platinum}p)", True


def message(rows: list[Row], kind: str, side: str, cfg, hidden_cheap: int = 0,
            *, as_of: dt.date | None = None, tz: dt.tzinfo | None = None) -> str:
    """The chat message, as Markdown: bold title with the date, what the
    brackets hold, one line per row, and how many cheap copies are left out.

    `side` is "offer" or "want". `rows` are the rows to show, in their order.
    """
    if (kind, side) not in _TITLES:
        raise ValueError(f"no message for {kind!r}, {side!r}")
    line_of = _offer_line if side == "offer" else _want_line
    lines, stamps = [], []
    for row in rows:
        line, priced = line_of(row, cfg)
        lines.append(line)
        if priced:
            stamps.append(row.price["fetched_at"])
    head = (f"**{_TITLES[(kind, side)]}** ({trading.TEXTS['as_of']} "
            f"{as_of or dt.date.today():%Y-%m-%d})")
    if stamps:
        what = ("per full stack and per single copy" if
                (kind, side) == ("arcane", "offer") else "per copy")
        checked = trading.date_span(stamps, tz)
        head += (f"\nPlatinum {what} in brackets: the cheapest seller on "
                 "warframe.market" + (f", checked {checked}." if checked else "."))
    blocks = [head]
    if lines:
        blocks.append("\n".join(lines))
    if hidden_cheap > 0:
        noun = "copy" if hidden_cheap == 1 else "copies"
        blocks.append(f"{hidden_cheap} more {noun} under "
                      f"{worth.min_platinum(cfg)}p.")
    return "\n\n".join(blocks) + "\n"
