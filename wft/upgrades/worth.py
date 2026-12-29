"""What of the mods and arcanes held is spare, and what that is worth.

`spare_mods` and `arcane_spare_cards` are the only places that decide what is
spare: every page, the message and a later booking of a trade go by them. Nothing here
reads a database or asks a service.

A price is a row of `upgrade_prices` (`wft.market.upgrades.stored`), or None.
The market knows two ranks only: unranked and maximum. A copy of any other
rank, and one whose rank could not be told, counts as unranked.
"""
from __future__ import annotations

import math
from typing import NamedTuple

from wft.i18n import N_

#: Unranked copies it takes to have one copy at rank 0, 1, 2, ...
LADDER = (1, 3, 6, 10, 15, 21)
#: Spares worth less than this are only counted, not listed: a mod per copy,
#: an arcane by what its spare cards are worth together.
MIN_PLATINUM = 5
#: A price with this many offers or fewer is no market price.
THIN_OFFERS = 2
#: A single spare arcane whose price is this or less has no value.
SINGLE_FLOOR = 1

#: The two ranks a price is for, as `Worth.parts` and the pages name them.
RANK0 = N_("Rank 0")
MAX_RANK = N_("Max rank")


def ladder(cfg) -> list[int]:
    """`trading.arcane_copies_per_rank`: rising positive whole numbers, one for
    each rank up to 5 at least; `LADDER` for anything else."""
    value = (cfg.get("trading.arcane_copies_per_rank", None)
             if cfg is not None else None)
    if (isinstance(value, list) and len(value) >= len(LADDER)
            and all(type(step) is int and step > 0 for step in value)
            and all(low < high for low, high in zip(value, value[1:]))):
        return list(value)
    return list(LADDER)


def _whole(cfg, key: str, default: int) -> int:
    """A setting that has to be a number of 0 or more, without its fraction;
    `default` when it is not one (or `cfg` is None)."""
    value = cfg.get(key, default) if cfg is not None else default
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    if isinstance(value, float) and not math.isfinite(value):
        return default
    return int(value) if value >= 0 else default


def min_platinum(cfg) -> int:
    """`trading.upgrade_min_platinum`; 0 lists everything."""
    return _whole(cfg, "trading.upgrade_min_platinum", MIN_PLATINUM)


def thin_offers(cfg) -> int:
    """`trading.upgrade_thin_offers`; 0 calls no price thin."""
    return _whole(cfg, "trading.upgrade_thin_offers", THIN_OFFERS)


def single_floor(cfg) -> int:
    """`trading.arcane_single_floor_platinum`; 0 gives every price a value."""
    return _whole(cfg, "trading.arcane_single_floor_platinum", SINGLE_FLOOR)


# -- what is spare -----------------------------------------------------------
def spare_mods(held: dict[int, int]) -> dict[int, int]:
    """rank -> count of everything but one copy of the highest rank held."""
    spare = {rank: count for rank, count in held.items() if count > 0}
    if spare:
        best = max(spare)            # an unknown rank (-1) is below every known
        spare[best] -= 1
        if not spare[best]:
            del spare[best]
    return spare


def _step(steps: list[int], rank: int) -> int:
    """Unranked copies in one copy of `rank`; an unknown rank is 1 copy."""
    return steps[min(rank, len(steps) - 1)] if rank > 0 else 1


def arcane_copies(held: dict[int, int], steps: list[int]) -> int:
    """What is held of one arcane, counted in unranked copies."""
    return sum(count * _step(steps, rank) for rank, count in held.items())


def _full(max_rank: int, steps: list[int]) -> int:
    """Unranked copies in one full stack, an arcane at maximum rank."""
    return _step(steps, max_rank)


def arcane_spare_cards(held: dict[int, int], max_rank: int,
                       steps: list[int]) -> dict[int, int]:
    """rank -> cards of one arcane that can be given away.

    A ranked arcane is taken to stay as it is, so only whole cards can go. One
    card of the highest rank held stays. The others go from the lowest rank up
    (an unknown rank first), each only while what is left still makes a full
    stack.
    """
    cards = {rank: count for rank, count in held.items() if count > 0}
    if not cards:
        return {}
    over = arcane_copies(cards, steps) - _full(max_rank, steps)
    cards[max(cards)] -= 1
    spare = {}
    for rank in sorted(cards):
        step = _step(steps, rank)
        going = min(cards[rank], max(over, 0) // step)
        if going:
            spare[rank] = going
            over -= going * step
    return spare


def arcane_spare(held: dict[int, int], max_rank: int,
                 steps: list[int]) -> int:
    """The cards of `arcane_spare_cards`, counted in unranked copies."""
    return arcane_copies(arcane_spare_cards(held, max_rank, steps), steps)


def arcane_missing(held: dict[int, int], max_rank: int,
                   steps: list[int]) -> int:
    """Unranked copies still needed for one full stack."""
    return max(_full(max_rank, steps) - arcane_copies(held, steps), 0)


# -- what it is worth --------------------------------------------------------
class Quote(NamedTuple):
    """One of the two prices of a thing, as a column shows it."""
    platinum: int | None     # cheapest seller; None when nothing is known
    offers: int              # sellers it was taken from
    thin: bool               # too few of them for a market price


def quote(price, at_max: bool, cfg) -> Quote:
    """The unranked price or the one at maximum rank out of a stored row.

    Without a row, or without a single offer, there is no price.
    """
    platinum = offers = None
    if price is not None:
        name = "max" if at_max else "rank0"
        platinum, offers = price[f"{name}_min"], price[f"{name}_count"]
    if platinum is None or not offers:
        return Quote(None, 0, False)
    return Quote(platinum, offers, offers <= thin_offers(cfg))


class Worth(NamedTuple):
    platinum: int | None     # None: no value can be given
    thin: bool               # a price used is thin: count it in no sum
    parts: tuple             # ((count, RANK0 or MAX_RANK, unit price or None),)


def at_maximum(rank: int, max_rank: int) -> bool:
    """Whether a copy of a mod goes at the price at maximum rank."""
    return max_rank > 0 and rank == max_rank


def mod_worth(spare: dict[int, int], max_rank: int, price, cfg) -> Worth:
    """Spare mods: a copy at maximum rank at that price, any other unranked.

    A part without a price adds nothing; without any price there is no value.
    """
    at_max = sum(count for rank, count in spare.items()
                 if at_maximum(rank, max_rank))
    parts, thin, total = [], False, None
    for count, label, ranked in ((at_max, MAX_RANK, True),
                                 (sum(spare.values()) - at_max, RANK0, False)):
        if not count:
            continue
        found = quote(price, ranked, cfg)
        parts.append((count, label, found.platinum))
        thin = thin or found.thin
        if found.platinum is not None:
            total = (total or 0) + count * found.platinum
    return Worth(total, thin, tuple(parts))


def arcane_worth(spare: int, max_rank: int, price, cfg) -> Worth:
    """Spare arcanes, `spare` in unranked copies: whole stacks at the price at
    maximum rank, the rest below a stack each at the unranked price.

    A part is (stacks, MAX_RANK, price of a stack) or (copies, RANK0, price of
    one). A whole stack is never valued at the unranked price, so without a
    price at maximum rank there is no value. A rest without a price adds
    nothing. A single copy at the floor price has no value either.
    """
    full = _full(max_rank, ladder(cfg))
    stacks, rest = divmod(spare, full) if max_rank > 0 else (0, spare)
    parts, thin, total, unvalued = [], False, 0, False
    if stacks:
        found = quote(price, True, cfg)
        parts.append((stacks, MAX_RANK, found.platinum))
        thin = found.thin
        if found.platinum is None:
            unvalued = True
        else:
            total += stacks * found.platinum
    if rest:
        found = quote(price, False, cfg)
        parts.append((rest, RANK0, found.platinum))
        thin = thin or found.thin
        if found.platinum is None:
            unvalued = unvalued or not stacks
        else:
            total += rest * found.platinum
            if spare == 1 and found.platinum <= single_floor(cfg):
                unvalued = True
    return Worth(None if unvalued or not parts else total, thin, tuple(parts))
