# Task 2: Database Auto Scaling
- Enable RDS storage autoscaling in Modify -> Storage; set max storage threshold to 3x-4x current storage (e.g., 400 GB for 100 GB) to handle result-day spikes while preventing runaway costs (storage cannot shrink).
- Scale reads with RDS Read Replicas across AZs; in Laravel config/database.php configure read.host (replicas) and write.host (primary) with sticky => true.
- Move to Aurora MySQL with replica auto scaling when spikes need fast replica scaling, low lag, or auto-growing storage up to 128 TiB; trigger on average replica CPUUtilization with target around 65%.
- CloudWatch alarms: CPUUtilization >= 80%, FreeStorageSpace <= 15% of allocated storage, ReplicaLag >= 5s.
