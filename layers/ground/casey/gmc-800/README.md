# Casey GMC-800 — fixed ground radiation station

First-party **surface ionizing-radiation** observations from a GQ Electronics **GMC-800** at Casey, Illinois.

## Ingest policy (always)

Every GMC-800 export is committed comprehensively:

1. Full **hourly** series for the whole window (`hourly_START_END.csv`) — every hour, min/mean/max/median CPM and µSv/h
2. **Daily** rollup + window stats in `latest.json` and a dated pointer
3. **Minute** CSVs under `minutes/YYYY-MM-DD.csv` when the export is attached
4. IGDR snapshot for the ingest date

Do not replace a comprehensive commit with a short latest-only window.

## Location

`MSDS-GMC800-CASEY` · 39.2974 N, 87.9818 W · America/Chicago · fixed · GQ GMC-800 · `cpm`, `usv_h`

## Current files

| File | Role |
|------|------|
| `station.json` | Site metadata |
| `latest.json` | Current window stats + daily rollup (2027-01-01 ingest) |
| `hourly_2026-12-09_2027-01-01.csv` | 544 hours (2027-01-01 ingest) |
| `2027-01-01.json` | Dated pointer for the 2027-01-01 ingest |
| `minutes/YYYY-MM-DD.csv` | Minute CPM/µSv/h for the new window |
| `hourly_2026-11-06_2026-11-29.csv` | Prior window (2026-11-29 ingest) |
| `2026-11-29.json` | Prior dated pointer |

## Ingest history

| Ingest | Window (Casey local time) | Minute readings | Hourly rows |
|---|---|---|---|
| 2026-09-16 | 2026-09-15 12:40 – 2026-09-16 09:40 | 1,233 | — |
| 2026-09-25 | 2026-09-16 10:01 – 2026-09-25 07:52 | 12,832 | 214 |
| 2026-10-09 | 2026-09-25 08:05 – 2026-10-09 09:30 | 20,244 | 338 |
| 2026-10-31 | 2026-10-09 10:00 – 2026-10-31 15:12 | 31,986 | 534 |
| 2026-11-29 | 2026-11-06 20:38 – 2026-11-29 11:53 | 32,596 | 544 |
| 2027-01-01 | 2026-12-09 21:11 – 2027-01-01 12:46 | 32,614 | 544 |

Window stats for 2027-01-01 ingest: mean 14.63 CPM / 0.095 µSv/h (min 2 / max 33 CPM).

For the 2027-01-01 ingest, three export rows were excluded from the derived series: one invalid timestamp, one conflicting duplicate timestamp, and one incomplete final minute. Details are recorded in latest.json under meta.data_quality. The export also has no reading for 2026-12-22 06:45.

## Units

CPM is counts per minute. µSv/h (microsieverts per hour) is the dose-rate estimate reported by the device export.

## Update cadence

Updates are **manual exports** from the counter using GQ Data Viewer 2.75, committed when an export is made. This folder is not a real-time feed.

Source: GQ Data Viewer 2.75. CC BY 4.0 with GQ Electronics attribution.
