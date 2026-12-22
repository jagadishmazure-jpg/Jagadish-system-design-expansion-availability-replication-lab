"""Eval gate: availability shortcuts that lie must be rejected."""
import sys
sys.path.insert(0, "src")
from sd_availability.core import *
def premature():
    return FailoverPair().failover()
def stale_write():
    p = FailoverPair()
    for _ in range(3): p.heartbeat(ok=False)
    p.failover(); return p.accept_write(token=1)
ATTACKS = [
    ("availability above 100%", lambda: downtime_minutes_per_year(101)),
    ("zero availability", lambda: downtime_minutes_per_year(0)),
    ("correlated parallel claim", lambda: parallel_availability([99.9, 99.9], independent=False)),
    ("empty series chain", lambda: series_availability([])),
    ("failover while leader healthy", premature),
    ("old leader writes after failover", stale_write),
    ("unknown replication mode", lambda: replication_outcome("telepathy")),
    ("negative lag", lambda: read_route(1, -2)),
]
fails = 0
for name, fn in ATTACKS:
    try:
        fn(); print(f"FAIL (accepted): {name}"); fails += 1
    except (TypeError, ValueError):
        print(f"PASS (rejected): {name}")
assert series_availability([99.9, 99.9]) < 99.9
print("PASS (honest series maths accepted)")
print("GATE:", "PASS" if fails == 0 else f"FAIL {fails}")
sys.exit(1 if fails else 0)
