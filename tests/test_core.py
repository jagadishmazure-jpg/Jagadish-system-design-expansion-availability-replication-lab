import pytest
from sd_availability.core import *

def test_nines():
    assert downtime_minutes_per_year(99) == pytest.approx(5259.6, abs=1)
    assert downtime_minutes_per_year(99.9) == pytest.approx(526.0, abs=1)
    assert downtime_minutes_per_year(99.99) == pytest.approx(52.6, abs=0.5)
    assert downtime_minutes_per_year(99.999) == pytest.approx(5.3, abs=0.2)

def test_series_and_parallel():
    assert series_availability([99.9, 99.9]) == pytest.approx(99.8001, abs=0.001)
    assert series_availability([99.9]*10) == pytest.approx(99.0, abs=0.05)
    assert parallel_availability([99.9, 99.9]) == pytest.approx(99.9999, abs=0.0001)
    with pytest.raises(ValueError):
        parallel_availability([99.9, 99.9], independent=False)

def test_error_budget():
    assert error_budget_minutes(99.9, 30) == pytest.approx(43.2, abs=0.2)

def test_failover_and_fencing():
    p = FailoverPair()
    with pytest.raises(ValueError): p.failover()
    for _ in range(3): p.heartbeat(ok=False)
    out = p.failover()
    assert out["leader"] == "standby" and out["fencing_token"] == 2
    with pytest.raises(ValueError): p.accept_write(token=1)
    assert p.accept_write(token=2) == "write accepted"

def test_replication_and_route():
    assert "waits" in replication_outcome("sync", followers_confirmed=0)
    assert "lost" in replication_outcome("async", leader_dies=True)
    assert "survive" in replication_outcome("semi-sync", leader_dies=True, followers_confirmed=1)
    with pytest.raises(ValueError): replication_outcome("magic")
    assert read_route(1, lag_seconds=2).startswith("leader")
    assert read_route(60, lag_seconds=2).startswith("follower")
