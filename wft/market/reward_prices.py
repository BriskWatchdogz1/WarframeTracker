"""What the rewards on screen sell for, asked while the choice is open.

Pressing the hotkey on a reward screen is the request: the ranking appears as
fast as it always did, and the prices follow. The stored ones are there from the
first moment. The number is the median of the up to five sell orders the market
returns (`wft.market.client.fetch_price`). Behind it the line says whether the
part is often or rarely sold (`client.fetch_sold`), asked after every price and
for the eye only. The number is shown, and it is one criterion
of the recommendation: `platinum_of` is the one value both read, and
`ranked_with` puts it into the ranking.

`look_up` runs on a worker thread (`ui.workers.reward_lookup`) with a database
connection of its own; nothing here touches Qt. `line` is the one place the
words are made: the card and the overlay both show what it returns, and
`reserve` is the widest line the overlay has to expect in the normal case.
"""
from __future__ import annotations

import threading
from typing import NamedTuple

from wft.i18n import N_, grouped, msg
from wft.market import client as market
from wft.relic.score import is_forma, rank

#: What is known about the price of one reward.
WAITING = "waiting"              # not answered yet
PRICED = "priced"
NO_SELLER = "no seller"          # traded, and nobody sells it now
UNTRADED = "untraded"            # not in the market's item list
UNREACHABLE = "unreachable"      # asked, and no usable answer came
PAUSED = "paused"                # not asked: the market refused a request


#: How often a part changes hands, when that is worth a word.
OFTEN = "often"
RARELY = "rarely"


class RewardPrice(NamedTuple):
    state: str
    platinum: int | None = None
    sold: int | None = None      # sales of the last `market.SOLD_DAYS` days
    pace: str | None = None      # OFTEN, RARELY, or None for in between


class PriceAnswer(NamedTuple):
    """What is known at one moment. `press` is the number the caller gave the
    lookup, so an answer to an earlier screen can be told from this one's."""
    press: int
    prices: dict                 # part_unique -> RewardPrice


#: The words under a reward, by state; a price shows its number instead.
_WORDS = {
    WAITING: N_("waiting"),
    NO_SELLER: N_("no seller"),
    UNTRADED: N_("not tradable"),
    UNREACHABLE: N_("market unreachable"),
    PAUSED: N_("lookups paused"),
}

#: The item list as a step of `look_up`, beside the names of parts.
_ITEM_LIST = object()


class _Sales(NamedTuple):
    """The sales figure of one part as a step of `look_up`."""
    unique: str

#: Held around one request, by lookups only and never by the interface thread.
#: A second press while the first one's request is still running waits for it
#: and then finds its answer stored, instead of asking the same again.
_ask_lock = threading.Lock()

#: The listings the market answered with a 4xx that was about them alone, by
#: slug, and when (`market.clock`). They are left alone for the pause: the same
#: rewards are on screen again and again.
_turned_down: dict[str, float] = {}


def enabled(cfg) -> bool:
    """`sources.market_reward_prices`, the box in Settings. Only a real `true`:
    a quoted "false" must not send requests nobody wanted."""
    return cfg.get("sources.market_reward_prices", True) is True


def counts(cfg) -> bool:
    """`sources.market_trade_counts`: whether the line says how often a part is
    sold. Only a real `true`, as for `enabled`."""
    return cfg.get("sources.market_trade_counts", True) is True


def _counting(cfg) -> tuple | None:
    """(often, rarely, how long a figure is current), None when switched off."""
    if not counts(cfg):
        return None
    return (*market.sold_thresholds(cfg), market.price_max_age(cfg))


def pace(sold: int, often: float, rarely: float) -> str | None:
    """The word for this many sales in `market.SOLD_DAYS` days; `often` and
    `rarely` are sales a day."""
    if sold >= often * market.SOLD_DAYS:
        return OFTEN
    if sold < rarely * market.SOLD_DAYS:
        return RARELY
    return None


def uniques_of(verdict) -> list[str]:
    """The parts of a reading that can have a price, each once. Not Forma, and
    not a card that was not recognised."""
    return list(dict.fromkeys(
        reward.part_unique for reward in verdict.rewards
        if reward.part_unique is not None and not is_forma(reward)))


def initial(verdict, cfg) -> dict | None:
    """The prices of a reading before the market was asked, or None when no
    price line is to be shown (switched off, or nothing was read).

    What the database holds as current is already in it, so that it counts in
    the first recommendation; no request is made."""
    if verdict is None or not enabled(cfg):
        return None
    return _stored(cfg, uniques_of(verdict))


def _stored(cfg, uniques: list[str]) -> dict:
    """What the database alone says about these parts; the rest is waiting."""
    from wft.data import db as dbq

    waiting = {unique: RewardPrice(WAITING) for unique in uniques}
    if not uniques:
        return waiting
    try:
        connection = dbq.connect(cfg.db_path)
        try:
            plan = market.lookup_plan(connection, uniques,
                                      market.catalogue_max_age(cfg),
                                      market.price_max_age(cfg))
            return _prices_of(connection, plan, {}, _counting(cfg))
        finally:
            connection.close()
    except Exception:  # noqa: BLE001 - the lookup that follows says what is wrong
        return waiting


def platinum_of(reward, prices: dict | None) -> int | None:
    """The platinum of one reward, None when its line shows no number. The one
    value the card and the ranking both read."""
    if prices is None or reward.part_unique is None or is_forma(reward):
        return None
    price = prices.get(reward.part_unique)
    if price is None or price.state != PRICED:
        return None
    return price.platinum


def ranked_with(verdict, prices: dict | None):
    """The same rewards ranked again, by the order of the reading, with these
    prices."""
    for reward in verdict.rewards:
        reward.platinum = platinum_of(reward, prices)
    return rank(verdict.rewards, verdict.order)


def marked(verdict) -> list:
    """The positions a verdict marks: the card to take and the alternative."""
    return [reward and reward.position
            for reward in (verdict.best, verdict.alternative)]


def line(reward, prices: dict | None) -> str | None:
    """The price line of one reward, or None when it gets none."""
    if prices is None:
        return None
    platinum = platinum_of(reward, prices)
    if platinum is not None:
        return _text(prices[reward.part_unique])
    if is_forma(reward):
        price = RewardPrice(UNTRADED)
    elif reward.part_unique is None:
        return None
    else:
        price = prices.get(reward.part_unique, RewardPrice(WAITING))
    return _text(price)


def reserve(reward, prices: dict | None) -> str | None:
    """The line whose width the overlay keeps free for this reward, or None when
    it gets no price line: the first one, so that its box does not get narrower
    when a number takes the place of "waiting"."""
    if line(reward, prices) is None:
        return None
    return _text(RewardPrice(WAITING))


def _text(price: RewardPrice) -> str:
    words = (grouped(price.platinum) if price.state == PRICED
             else _WORDS[price.state])
    text = msg("platinum: {price}", price=words)
    if price.state == PRICED and price.pace == OFTEN:
        return msg("{line}  ·  often sold", line=text)
    if price.state == PRICED and price.pace == RARELY:
        return msg("{line}  ·  rarely sold", line=text)
    return text


def _of_row(row) -> RewardPrice:
    if row["sell_min"] is None:
        return RewardPrice(NO_SELLER)
    return RewardPrice(PRICED, row["sell_median"])


def _settled(prices: dict, state: str) -> dict:
    """`prices` with every reward still waiting set to `state`."""
    return {unique: RewardPrice(state) if price.state == WAITING else price
            for unique, price in prices.items()}


def _prices_of(connection, plan, asked: dict, counting: tuple | None) -> dict:
    """The prices the database holds, and the answers of this lookup.

    `asked` maps the slugs this lookup asked about to their row, or to None
    when no answer came or none is to be asked for. What is neither is still
    waiting. `counting` is what `_counting` gave.
    """
    prices = {}
    for unique, state in plan.states.items():
        price = RewardPrice(WAITING)
        if state == market.UNTRADED:
            price = RewardPrice(UNTRADED)
        elif state != market.UNKNOWN:
            slug = market.slug_for(connection, unique)
            if state == market.CURRENT:
                price = _of_row(market.stored_price(connection, slug))
            elif slug in asked:
                row = asked[slug]
                price = (RewardPrice(UNREACHABLE) if row is None
                         else _of_row(row))
            if counting is not None and price.state == PRICED:
                often, rarely, max_age = counting
                sold = market.cached_sold(connection, slug, max_age)
                if sold is not None:
                    price = price._replace(sold=sold,
                                           pace=pace(sold, often, rarely))
        prices[unique] = price
    return prices


def _next_step(connection, plan, asked: dict, listed: bool, pause: float,
               prices: dict, counted: set | None):
    """What to ask next: a part, `_ITEM_LIST`, a `_Sales`, or None when nothing
    is left.

    The parts with a market name first, because each answer is a price. The
    item list only for a part missing from it, once per lookup, and not while
    a failed attempt is recent. The sales figures last, so that they delay no
    price: for a part whose line shows a number and has none that is current.
    `counted` holds the slugs this lookup asked that about, None when none is
    to be asked.
    """
    for unique in plan.pending:
        if (plan.states[unique] == market.ASK
                and market.slug_for(connection, unique) not in asked):
            return unique
    if plan.unknown and not listed and not market.catalogue_failed(connection, pause):
        return _ITEM_LIST
    if (counted is None or market.statistics_failed(connection, pause)
            or market.paused(connection, pause)):
        return None
    for unique, price in prices.items():
        if (price.state != PRICED or price.platinum is None
                or price.sold is not None):
            continue
        slug = market.slug_for(connection, unique)
        if (slug not in counted and market.stores_sales(
                market.stored_price(connection, slug))):
            return _Sales(unique)
    return None


def _refresh_list(connection, timeout: float) -> None:
    """Fetch the item list, and remember it when that fails.

    A refusal is remembered by the client already and pauses every lookup.
    """
    try:
        market.refresh_catalogue(connection, timeout)
    except market.MarketRefused:
        raise
    except Exception:
        market._stamp(connection, market.CATALOGUE_FAILED_STAMP)
        raise


def look_up(cfg, press: int, uniques: list[str],
            value=lambda _answer: None, cancel=lambda: False,
            report=lambda _message: None) -> PriceAnswer:
    """The prices of these parts: the stored ones at once, then the market's.

    `value` gets a `PriceAnswer` whenever more is known, `cancel` is asked
    before every request, `report` gets one line when something went wrong.
    Never raises: a reward screen without prices is still a reward screen.
    """
    from wft.data import db as dbq

    timeout = market.reward_timeout(cfg)
    pause = market.pause_hours(cfg)
    max_age = market.price_max_age(cfg)
    asked: dict = {}
    listed = False
    counting = _counting(cfg)
    counted: set | None = None if counting is None else set()
    prices = {unique: RewardPrice(WAITING) for unique in uniques}
    connection = None

    def look():
        """What there is to ask, and the prices, as both stand now."""
        for slug, when in _turned_down.copy().items():
            if market.clock() - when < pause * 3600:
                asked.setdefault(slug, None)
        plan = market.lookup_plan(connection, uniques,
                                  market.catalogue_max_age(cfg), max_age)
        return plan, _prices_of(connection, plan, asked, counting)

    try:
        connection = dbq.connect(cfg.db_path)
        while True:
            plan, prices = look()
            if cancel():
                return PriceAnswer(press, prices)
            value(PriceAnswer(press, dict(prices)))
            if _next_step(connection, plan, asked, listed, pause,
                          prices, counted) is None:
                break
            with _ask_lock:
                if cancel():
                    return PriceAnswer(press, prices)
                # Again, because the lookup before may have answered meanwhile:
                # both what to ask, and the prices an error below would leave.
                plan, prices = look()
                step = _next_step(connection, plan, asked, listed, pause,
                                  prices, counted)
                if step is None:
                    continue
                if market.paused(connection, pause):
                    report("platinum prices: not asked, the market refused a "
                           f"request within the last {market.hours_words(pause)}")
                    prices = _settled(prices, PAUSED)
                    break
                try:
                    if isinstance(step, _Sales):
                        slug = market.slug_for(connection, step.unique)
                        counted.add(slug)
                        market.fetch_sold(connection, slug, timeout)
                    elif step is _ITEM_LIST:
                        listed = True
                        _refresh_list(connection, timeout)
                    else:
                        slug = market.slug_for(connection, step)
                        asked[slug] = None
                        asked[slug] = market.price_for(
                            connection, step, fetch=True, max_age_hours=max_age,
                            timeout=timeout)
                except market.MarketRefused as exc:
                    report(f"platinum prices: {exc}")
                    prices = _settled(prices, PAUSED)
                    break
                except market.MarketError as exc:
                    report(f"platinum prices: {exc}")
                    if isinstance(step, _Sales):
                        # The prices are all there. No answer, or a fault of
                        # the server, would meet the next part as well; the
                        # rest is remembered by `fetch_sold`.
                        if (isinstance(exc, market.MarketUnreachable)
                                or (exc.code or 0) >= 500):
                            break
                        counted = None
                        continue
                    # Any other 4xx is about this one listing. Everything else
                    # would meet the next request as well.
                    if exc.code is None or not 400 <= exc.code < 500:
                        break
                    if step is not _ITEM_LIST:
                        _turned_down[slug] = market.clock()
    except Exception as exc:  # noqa: BLE001 - the prices are an extra
        report(f"platinum prices: {type(exc).__name__}: {exc}")
    finally:
        if connection is not None:
            connection.close()
    return PriceAnswer(press, _settled(prices, UNREACHABLE))
