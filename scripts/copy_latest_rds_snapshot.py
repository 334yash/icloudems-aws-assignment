import boto3
from datetime import datetime, timezone

src = boto3.client("rds", region_name="ap-south-1")
dst = boto3.client("rds", region_name="ap-south-2")
snaps = src.describe_db_snapshots(DBInstanceIdentifier="icloudems-prod-mysql", SnapshotType="automated")["DBSnapshots"]
latest = sorted(snaps, key=lambda x: x["SnapshotCreateTime"], reverse=True)[0]
target_id = "icloudems-prod-mysql-dr-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M")
resp = dst.copy_db_snapshot(SourceDBSnapshotIdentifier=latest["DBSnapshotArn"], TargetDBSnapshotIdentifier=target_id, SourceRegion="ap-south-1", CopyTags=True)
print("Copied:", resp["DBSnapshot"]["DBSnapshotIdentifier"])
