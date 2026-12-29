"""The words for a row of mods or arcanes (`wft.upgrades.lists.Row`), for every
page that shows one: what is held, what a copy counts to and the two prices."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTableWidgetItem

from ui import theme
from ui.widgets.words import mod_type_word
from wft.ages import local_time
from wft.i18n import dated, shown, t, tn
from wft.upgrades import holdings, worth

#: What a cell without a figure shows.
NO_FIGURE = "\u2014"


def rank_word(rank: int) -> str:
    return (t("rank not known") if rank == holdings.UNKNOWN_RANK
            else f"R{rank}")


def have_text(row) -> str:
    """"R10 ×1, R0 ×3", highest rank first. A requiem mod has charges, not
    ranks."""
    if not row.held:
        return NO_FIGURE
    if row.special == "requiem":
        return t("×{count} (charges)", count=sum(row.held.values()))
    return ", ".join(f"{rank_word(rank)} ×{count}"
                     for rank, count in sorted(row.held.items(), reverse=True))


def max_text(row) -> str:
    """The highest rank, or a dash for a thing without ranks."""
    if row.max_rank <= 0 or row.special == "requiem":
        return NO_FIGURE
    return f"R{row.max_rank}"


def type_text(row) -> str:
    """What a mod is for; a special thing without such a word is named as
    what it is."""
    word = mod_type_word(row.mod_type)
    if row.special in ("riven", "operator") or not word:
        word = mod_type_word(row.special)
    return str(shown(word)) if word else NO_FIGURE


def arcane_units(cards: dict, cfg) -> int:
    """Cards of one arcane counted in unranked copies."""
    return worth.arcane_copies(cards, worth.ladder(cfg))


def copies(row, cfg) -> int:
    """What the COPIES column counts: mods as cards, arcanes as unranked
    copies, which is what the way to maximum rank is counted in."""
    if row.kind == "arcane":
        return arcane_units(row.held, cfg)
    return sum(row.held.values())


def to_max_text(row, cfg) -> str:
    """"16 more", "done" or "done, 31 spare" for an ordinary arcane."""
    if row.special is not None:
        return NO_FIGURE
    if row.missing:
        return t("{count} more", count=row.missing)
    spare = arcane_units(row.spare, cfg)
    return t("done, {count} spare", count=spare) if spare else t("done")


def price_quote(row, at_max: bool, cfg) -> worth.Quote:
    """One of the two prices of a row; nothing at maximum rank for a thing
    without ranks."""
    if at_max and max_text(row) == NO_FIGURE:
        return worth.Quote(None, 0, False)
    return worth.quote(row.price, at_max, cfg)


def _only(found) -> str:
    return tn("only {n} offer", "only {n} offers", found.offers)


def price_text(row, at_max: bool, cfg, compact: bool = False) -> str:
    """"4p", "12p (only 2 offers)" or a dash. `compact` leaves the offers to
    the tooltip."""
    found = price_quote(row, at_max, cfg)
    if found.platinum is None:
        return NO_FIGURE
    if found.thin and not compact:
        return tn("{price}p (only {n} offer)", "{price}p (only {n} offers)",
                  found.offers, price=found.platinum)
    return f"{found.platinum}p"


def price_tooltip(row, at_max: bool, cfg, compact: bool = False) -> str:
    """The day the price was asked for, "" without a price; in a compact cell
    with a thin price also how few offers it rests on.

    A compact cell says both prices underneath as well: the table it is in
    is narrow, and the column of the other price may have gone.
    """
    found = price_quote(row, at_max, cfg)
    said = []
    if found.platinum is not None:
        if compact and found.thin:
            said.append(_only(found))
        moment = local_time(row.price["fetched_at"])
        if moment:
            said.append(t("checked {date}", date=dated(moment.date())))
    lines = [" · ".join(said)] if said else []
    if compact:
        both = [(t("Rank 0"), price_text(row, False, cfg)),
                (t("Max rank"), price_text(row, True, cfg))]
        lines += [f"{head}: {text}" for head, text in both
                  if text != NO_FIGURE]
    return "\n".join(lines)


def fill_price(item: QTableWidgetItem, row, at_max: bool, cfg,
               compact: bool = False) -> None:
    """Write one price into an existing cell, so that a new price moves
    neither the selection nor the place in the table. A thin price is dimmed."""
    item.setText(price_text(row, at_max, cfg, compact))
    item.setToolTip(price_tooltip(row, at_max, cfg, compact))
    item.setData(Qt.ForegroundRole, theme.qcolor(theme.TEXT_DIM)
                 if price_quote(row, at_max, cfg).thin else None)


def price_item(row, at_max: bool, cfg,
               compact: bool = False) -> QTableWidgetItem:
    item = QTableWidgetItem()
    item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
    fill_price(item, row, at_max, cfg, compact)
    return item
