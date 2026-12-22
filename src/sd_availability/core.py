"""Nines, series/parallel availability, failover, replication lag. Stdlib only."""

def _pct(name, v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise TypeError(f"{name} must be a number")
    if not 0 < v <= 100:
        raise ValueError(f"{name} must be in (0, 100]")
    return float(v)

def downtime_minutes_per_year(availability_pct):
    return round(365.25 * 24 * 60 * (1 - _pct("availability_pct", availability_pct) / 100.0), 1)

def series_availability(parts_pct):
    if not parts_pct:
        raise ValueError("need at least one part")
    result = 1.0
    for p in parts_pct:
        result *= _pct("part", p) / 100.0
    return round(result * 100, 4)

def parallel_availability(parts_pct, independent=True):
    if not parts_pct:
        raise ValueError("need at least one part")
    if not independent:
        raise ValueError("parallel maths is invalid when failures are correlated")
    fail = 1.0
    for p in parts_pct:
        fail *= 1 - _pct("part", p) / 100.0
    return round((1 - fail) * 100, 6)

def error_budget_minutes(slo_pct, window_days=30):
    p = _pct("slo_pct", slo_pct)
    if isinstance(window_days, bool) or not isinstance(window_days, (int, float)) or window_days <= 0:
        raise ValueError("window_days must be positive")
    return round(window_days * 24 * 60 * (1 - p / 100.0), 1)

class FailoverPair:
    """Active-passive with heartbeat and fencing token against split-brain."""
    def __init__(self):
        self.leader = "primary"; self.fencing_token = 1; self.heartbeats_missed = 0
    def heartbeat(self, ok=True):
        self.heartbeats_missed = 0 if ok else self.heartbeats_missed + 1
        return self.heartbeats_missed
    def failover(self, threshold=3):
        if self.heartbeats_missed < threshold:
            raise ValueError("refusing failover: leader may still be alive")
        self.leader = "standby" if self.leader == "primary" else "primary"
        self.fencing_token += 1; self.heartbeats_missed = 0
        return {"leader": self.leader, "fencing_token": self.fencing_token}
    def accept_write(self, token):
        if token != self.fencing_token:
            raise ValueError("stale leader fenced off: token mismatch (split-brain guard)")
        return "write accepted"

def replication_outcome(mode, leader_dies=False, followers_confirmed=0):
    if mode not in ("sync", "async", "semi-sync"):
        raise ValueError("mode must be sync, async, or semi-sync")
    if mode == "sync" and followers_confirmed < 1:
        return "write waits: no follower confirmed yet"
    if leader_dies and mode == "async":
        return "newest writes may be lost (async gap)"
    if leader_dies and followers_confirmed >= 1:
        return "confirmed writes survive on a follower"
    return "write acknowledged"

def read_route(seconds_since_own_write, lag_seconds, own_write_window=5):
    for name, v in (("seconds_since_own_write", seconds_since_own_write), ("lag_seconds", lag_seconds)):
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0:
            raise ValueError(f"{name} must be >= 0")
    if seconds_since_own_write < own_write_window and lag_seconds > 0:
        return "leader (avoid stale follower read)"
    return "follower (spread the reads)"
