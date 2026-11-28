# Task 5: Snapshots and PITR
- DLM policy: daily EBS snapshots for tagged instances, retaining 7 daily and 4 weekly snapshots.
- RDS automated backups set to 7 days (includes transaction logs for PITR; removed with retention/instance deletion) vs manual snapshots (kept until manually deleted).
- Restore to 10:15 AM yesterday: RDS Console -> Databases -> select DB -> Actions -> Restore to point in time -> choose yesterday 10:15 AM -> launch as a new DB instance and verify.
