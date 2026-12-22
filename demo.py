import sys
sys.path.insert(0, "src")
from sd_availability.core import *
for p in (99, 99.9, 99.99, 99.999):
    print(p, "% ->", downtime_minutes_per_year(p), "min downtime/year")
print("series 2 x 99.9:", series_availability([99.9, 99.9]))
print("series 10 x 99.9:", series_availability([99.9]*10))
print("parallel 2 x 99.9:", parallel_availability([99.9, 99.9]))
print("error budget 99.9 over 30d:", error_budget_minutes(99.9), "min")
pair = FailoverPair()
for _ in range(3): pair.heartbeat(ok=False)
print("failover:", pair.failover())
print("async + leader dies:", replication_outcome("async", leader_dies=True))
print("read 1s after own write, lag 2s:", read_route(1, 2))
