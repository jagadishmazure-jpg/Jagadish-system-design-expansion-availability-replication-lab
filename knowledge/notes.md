# Notes - Availability and Replication Depth

- Nines: 99% = days/year, 99.9% ~8.8h, 99.99% ~52min, 99.999% ~5min.
- SLI (measure) -> SLO (target) -> SLA (customer promise).
- Series multiplies down; parallel up only with independent failures.
- Failover active-passive vs active-active; split-brain and fencing.
- Replication: leader-follower, sync/async/semi-sync, lag, conflicts, quorum.
- Replication is not a backup. Keep separate backups.
- Learners: work through our Confluence pages and this portfolio lab together.
