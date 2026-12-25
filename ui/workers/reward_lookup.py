"""The price lookup of the reward screen, off the interface thread.

`start` runs `wft.market.reward_prices.look_up` in a `TaskWorker` and brings
its answers back. The Rewards page calls it as `reward_lookup.start(...)`,
through the module, so the tests can put a stand-in there.
"""
from __future__ import annotations

import time

from ui.workers.task import TaskWorker
from wft.market import client as market
from wft.market.reward_prices import look_up

#: Lookups still running. The page keeps only the newest; one that was
#: cancelled still has its request open, and a QThread that is collected while
#: it runs takes the process with it.
_in_flight: set = set()


def start(cfg, press: int, uniques: list[str], on_answer, on_log) -> TaskWorker:
    """Look these parts up; `on_answer` gets every `PriceAnswer`, `on_log` text.

    Both must be a signal or a bound method of a widget: a plain function has
    no thread of its own and may be called on the worker's.
    """
    worker = TaskWorker(look_up, cfg, press, uniques)
    _in_flight.add(worker)
    worker.finished.connect(lambda w=worker: _in_flight.discard(w))
    worker.progress_value.connect(on_answer)
    worker.finished_ok.connect(on_answer)
    worker.progress.connect(on_log)
    worker.failed.connect(on_log)
    worker.start()
    return worker


def wait_for_lookups(cfg) -> bool:
    """Tell the running lookups to stop and wait for them; whether all ended.

    Each ends with the request it is in, which usually takes the timeout for
    connecting and for reading at most, after a wait for the throttle. That is
    no upper limit: the timeout counts for every address of the server and for
    every piece of the answer, and looking up its name has none. A QThread still
    running when Python tears down aborts the process, so on False the caller
    has to leave without that (`ui.app.leave`).
    """
    workers = list(_in_flight)
    for worker in workers:
        worker.cancel()
    deadline = (time.monotonic() + 2 * market.reward_timeout(cfg)
                + market.MIN_INTERVAL)
    ended = [worker.wait(max(0, int((deadline - time.monotonic()) * 1000)))
             for worker in workers]
    return all(ended)
