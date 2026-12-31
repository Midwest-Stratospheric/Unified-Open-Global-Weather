# Unified Open Global Weather (UOGW) Documentation

Version: 1.20.0 (frozen December 31, 2026)
Curator: Aerostratospheric Incorporated (https://www.aerostratospheric.com)
Author: Jeremy David Higgs (ORCID: 0009-0008-0022-6241)
Public Documentation: https://www.aerostratospheric.com/uogw-documentation.html
Main Technical Paper: https://www.aerostratospheric.com/research/uogw-paper.html
Companion Data Quality Paper: https://www.aerostratospheric.com/research/uogw-data-quality.html

## 1. Overview

Unified Open Global Weather (UOGW) is an open, versioned atmospheric data commons and automated discovery layer curated by Aerostratospheric Incorporated. UOGW organizes public atmospheric, marine, upper air, stratospheric, space weather, satellite, and local ground observations into consistent JSON packages updated by scheduled GitHub Actions workflows. UOGW does not replace official agency archives or warning systems. It provides transparent, reproducible, versioned access with clear source attribution and automated research screening.

## 2. Data Sources, Attribution, and Licenses

UOGW registers 31 public data providers in sources/registry.json and indexes 38 datasets in catalog/catalog.json across seven domain layers:

| Layer | Representative Sources | Original License / Terms |
|---|---|---|
| Ground and Surface | Open-Meteo global city sampling (34 cities), NOAA NWS regional observations, NOAA NCEI GHCN-Daily station index (133,041 stations across 218 countries), Aerostratospheric local ground stations in Casey, Illinois | Public domain (U.S. federal), CC BY 4.0 (Open-Meteo, Aerostratospheric) |
| Marine | NOAA National Data Buoy Center (NDBC) station directory (1,945 stations) and realtime buoy samples (8 target buoys), Argo, ICOADS, NOAA Tides | Public domain / provider open terms |
| Upper Air | NOAA NCEI Integrated Global Radiosonde Archive (IGRA v2, 2,931 stations indexed; Lincoln, IL station ILX parsed daily) | Public domain |
| Stratospheric and Atmosphere | Open-Meteo CAMS ozone and UV index, SWOOSH, QBO, WOUDC, SHADOZ | Provider open terms / CC BY 4.0 |
| Space Weather | NOAA Space Weather Prediction Center (SWPC) Kp index, solar wind, GOES X-ray flux, F10.7 solar radio flux, geomagnetic summary | Public domain |
| Satellite and Reanalysis | GOES open radiance index, NASA MERRA-2, COSMIC radio occultation, ECMWF open data, Copernicus CDS | Public domain / provider open terms |
| Flight and Research | Aerostratospheric near space flight products, NASA GLOBE station registration (GO-4VW9B) | CC BY 4.0 |

Code, Python scripts, and GitHub Actions workflows in this repository are licensed under the MIT License. Curated catalogs, indexes, science packages, and documentation produced by Aerostratospheric Incorporated are licensed under CC BY 4.0. Original agency observations always retain their original provider licenses. See LICENSE and layers/ATTRIBUTION.md.

## 3. Architecture and Data Pipeline

UOGW runs entirely on public GitHub Actions infrastructure with 32 scheduled and dispatchable workflows in .github/workflows/ and 21 Python scripts in scripts/. No private compute server or external database is required.

Core pipeline stages:
1. Daily Ingestion Workflows: Independent workflows fetch ground samples (global-samples-daily.yml), marine buoys (ndbc-marine-daily.yml), upper air indexes (igra-index-daily.yml), international station indexes (international-indexes-daily.yml), satellite indexes (satellite-radiance-daily.yml), open sources (open-sources-daily.yml), ozone and UV (ozone-and-hub-visuals.yml), space weather (space-gfs-snapshot.yml), and local Casey ground feeds (msds-ground-daily.yml, ingest-xsense-ground.yml).
2. Rolling Baseline and Anomaly Screening: rolling-baseline-daily.yml summarizes recent city observations, and anomaly-detection-daily.yml computes absolute threshold flags and multi-method z-scores (z_pop, z_sample, z_mad, s_range, percentile) against a 7-day rolling window.
3. Science Packaging and Visuals: daily-research-package.yml, science-analytics-daily.yml, and charts-daily.yml assemble combined daily JSON packages and degree Fahrenheit charts.
4. Catalog, FAIR Metadata, Health, and Releases: catalog-rebuild.yml updates status/last_update.json, fair-metadata-daily.yml refreshes data/latest/fair-metadata.json, health-monitor.yml and scripts/heal_latest.py verify 11 endpoints and maintain rollback snapshots, and weekly-release.yml packages versioned ZIP archives and GitHub Releases.

## 4. Data Format and Schema

All curated endpoints are UTF-8 JSON documents with explicit UTC ISO 8601 timestamps (generated_at_utc or updated_utc) and schema tags where defined:
- data/latest/science-package.json (uogw.science_package.v1): Combined daily observations and research summary.
- data/latest/science-analytics.json: Global extremes, heat index flags, and summary metrics.
- data/latest/anomaly-report.json (uogw.anomaly_report.v2): Absolute threshold flags, per-city z-score bundles (zscore_by_city), and severity counts (alert, watch, info).
- data/latest/rolling-baseline.json: Rolling city temperature statistics.
- data/latest/hub-endpoints.json: Machine readable map consumed by the Aerostratospheric Data Hub.
- catalog/catalog.json (api_version: 1.1): Master dataset catalog of 38 datasets.
- status/health.json (uogw.health_report.v1) and status/last_update.json: Pipeline freshness and health status.

## 5. API and Raw Endpoints

Every latest JSON file can be fetched directly over HTTPS from GitHub raw URLs without authentication:
- Master catalog: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/catalog/catalog.json
- Science package: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/data/latest/science-package.json
- Anomaly report: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/data/latest/anomaly-report.json
- Global cities sample: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/layers/ground/samples/cities-latest.json
- NDBC marine realtime sample: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/layers/marine/ndbc/realtime-latest.json
- Health status: https://raw.githubusercontent.com/Midwest-Stratospheric/Unified-Open-Global-Weather/main/status/health.json

## 6. How to Use UOGW

Fetch any endpoint with curl or Python. For reproducible research, pin a release tag such as v1.20.0 or a commit SHA instead of main.

## 7. Update Cadence

Automated ingestion and analytics workflows run daily on UTC cron schedules via GitHub Actions. Health monitoring runs daily at 23:00 UTC. Weekly release archives are packaged every Monday at 12:00 UTC or on manual dispatch. Local hardware feeds that depend on manual exports (such as the Casey GMC-800 radiation counter or xSense CSV drops) update only when new files are committed.

## 8. Outlier Handling and Data Quality

UOGW preserves all raw observations without dropping, clamping, or interpolating values. Missing upstream sentinels (such as IGRA -9999 and -8888 or NDBC MM) are normalized to JSON null. Statistical and absolute threshold screening runs downstream in .github/workflows/anomaly-detection-daily.yml using thresholds defined in analytics/anomaly-thresholds.json. Full technical details are documented in docs/OUTLIER_HANDLING.md, docs/DATA_QUALITY.md, the Outlier Handling Appendix of the main UOGW paper, and the companion Data Quality paper.

## 9. Known Limitations

- UOGW is a research screening and discovery commons, not an operational weather warning system.
- No hard physical plausibility rejection, rate of change spike filter, or stuck sensor flatline detector is applied at ingest.
- Several local Casey hardware feeds (external, lightning, gmc-800, xsense) rely on external or manual exports and can lag behind automated global feeds.
- Daily snapshot continuity from August 4 through December 31, 2026 is 149 of 150 calendar days (one missing snapshot on August 27, 2026).

## 10. How to Cite

See CITATION.cff, codemeta.json, .zenodo.json, and docs/Citation.md for full citations for release v1.20.0 and both accompanying papers.
