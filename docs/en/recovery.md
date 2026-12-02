# Backup & Disaster Recovery Runbook

> Day 49 VegetationCover · primary evidence: [`reports/v3`](../../reports/v3/), runtime code and model registry. Audit date: 2 December 2026.

## Critical backup set
**P0:** `models/v3/resunet_best_v3.pt` plus checksum; paired LandCover.ai imagery/masks with license evidence; executed V3 notebook; `reports/v3/` including scene split and run manifest; exact Git commit. **P1:** V4 artifacts, frontend screenshots, dependency lock files, environment examples. Virtualenv and node_modules are regenerable rather than canonical backups.

## 3-2-1 plan — not yet verified
Maintain a working D: copy, second backup on an independent physical disk, and encrypted/offsite copy within dataset permissions. Current second backup path and recovery drill are **UNKNOWN**. Confirm rights before copying raw imagery or weights to public cloud. Store checksum inventory outside any single backup volume.

## Safe PowerShell example
```powershell
$root='D:\porto\100 day\day 49'
$backup='E:\Backups\VegetationCover_Day49'  # replace with a real independent disk
New-Item -ItemType Directory -Force -Path $backup | Out-Null
Copy-Item "$root\models\v3\resunet_best_v3.pt" "$backup\resunet_best_v3.pt" -ErrorAction Stop
Get-FileHash "$backup\resunet_best_v3.pt" -Algorithm SHA256
```
This is **not executed** and E: is illustrative, not an asserted destination. Back up raw dataset only after license and storage review.

## Restore drill
Clone repository, verify commit, restore trusted checkpoint with exact SHA-256, recover authorized dataset source, create Python/Node environments, run backend tests and real-checkpoint smoke test, start both servers, test an actual RGB image and record date/operator/results. Reject a corrupted checkpoint; seek another known-good backup. Inference can work with weights without retraining data, but retraining cannot be reproduced until the dataset is accessible.

[Back to index](README.md) · [Bahasa Indonesia](../id/recovery.md)
