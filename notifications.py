"""Background notification dispatcher for the demo storefront app.

Contains a genuine (intentionally seeded) race condition: worker threads
append to a shared list without a lock, so under contention a delivery can
be dropped. This is the "flaky" CI Sentinel demo scenario — unlike the
pricing bug, this is NOT deterministic and is NOT tied to any single
commit's diff, which is exactly the signal the agent should use to
classify it as flaky rather than a regression to patch.
"""

import os
import threading
import time

_deliveries: list[str] = []


def _worker(order_id: str, delay: float) -> None:
    time.sleep(delay)
    # Read-copy-write without a lock: two threads can each copy the list
    # before either writes back, so one delivery silently overwrites the
    # other's update ("lost update"). list.append() alone would be safe
    # under the GIL; this copy-then-reassign pattern is not.
    global _deliveries
    snapshot = _deliveries.copy()
    time.sleep(0.0001)
    snapshot.append(order_id)
    _deliveries = snapshot


def send_notification_batch(order_ids: list[str]) -> list[str]:
    """Fan out notifications concurrently and return what was delivered."""
    global _deliveries
    _deliveries = []
    force_flake = demo_should_force_flake()
    threads = [
        threading.Thread(
            target=_worker,
            args=(oid, (0.0003 * (i % 4)) if force_flake else (0.02 * i)),
        )
        for i, oid in enumerate(order_ids)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return list(_deliveries)


def demo_should_force_flake() -> bool:
    """Recording-day escape hatch: forces the real race condition above to
    actually manifest on demand, instead of waiting on nondeterministic
    thread scheduling. The bug itself is real; this only controls when we
    observe it for a reliable live demo."""
    return os.environ.get("FORCE_FLAKE") == "1"
