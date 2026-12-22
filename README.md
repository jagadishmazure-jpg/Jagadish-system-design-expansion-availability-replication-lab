# Availability and Replication Depth Lab

By Aventure Cloud

A small, offline, standard-library-only Python lab. No cloud resources are
created and nothing here needs a network connection. Learners work through
our Confluence pages and this portfolio lab together, from basic to expert.

## Run it

```bash
python3 demo.py
python3 eval_gate.py
python3 -m pytest -q
```

## Demo output (real run)

```text
99 % -> 5259.6 min downtime/year
99.9 % -> 526.0 min downtime/year
99.99 % -> 52.6 min downtime/year
99.999 % -> 5.3 min downtime/year
series 2 x 99.9: 99.8001
series 10 x 99.9: 99.0045
parallel 2 x 99.9: 99.9999
error budget 99.9 over 30d: 43.2 min
failover: {'leader': 'standby', 'fencing_token': 2}
async + leader dies: newest writes may be lost (async gap)
read 1s after own write, lag 2s: leader (avoid stale follower read)
```

## Eval gate output (real run)

```text
PASS (rejected): availability above 100%
PASS (rejected): zero availability
PASS (rejected): correlated parallel claim
PASS (rejected): empty series chain
PASS (rejected): failover while leader healthy
PASS (rejected): old leader writes after failover
PASS (rejected): unknown replication mode
PASS (rejected): negative lag
PASS (honest series maths accepted)
GATE: PASS
```

## Test output (real run)

```text
   Building jagadish-system-design-expansion-availability-replication-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-availability-replication-lab
      Built jagadish-system-design-expansion-availability-replication-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-availability-replication-lab
Installed 1 package in 1ms
.....                                                                    [100%]
5 passed in 0.04s
```

## Honest limits

Arithmetic and a two-node teaching model. Real failover needs consensus, storage fencing, and game-day testing; heartbeat thresholds here are illustrative. No cloud resources are created.
