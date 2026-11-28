# iCloudEMS AWS Cloud Engineer (AI) - Technical Assignment

## Overview
Configuration templates, scripts, design documents, and console evidence for the **iCloudEMS** university ERP assignment.

## What Was Completed & Captured
- **Auto Scaling Group (`YASH`):** Configured with `ERP-Web-LT`, 2 Availability Zones, target tracking scale-out policy (capacity scaled from 1 to 2 in activity history), and a scheduled action (`Result-Day-Sca...` setting desired/min capacity to 3, max 4)[cite: 6, 7].
- **IAM Users:** Created team users (`@dev-1`, `@dev2`, `@devops-1`, `auditor-1`) with group assignments[cite: 8].
- **Repository Artifacts:** Added `iam/`, `docker/` (multi-stage Dockerfile + compose with FastAPI `/predict`), `ci/` (`Jenkinsfile` and `.gitlab-ci.yml`), `scripts/` (`copy_latest_rds_snapshot.py`), and `design/` (Tasks 2, 5, and 10).

## Notes & Next Steps
- Initial AWS account verification / region differences (ASG screenshots were captured in `eu-north-1` while target assignment regions are `ap-south-1` and `ap-south-2`) are noted for walkthrough transparency[cite: 6, 7].
- Next steps once account verification/region alignment is complete: replicate the setup in `ap-south-1` / `ap-south-2`, run `stress-ng` verification, attach least-privilege IAM policies/roles, test S3 replication & ALB rules, and tear down billable resources afterward.
