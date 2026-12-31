# Data Quality Assessment Summary (UOGW v1.20.0)

Full companion paper: https://www.aerostratospheric.com/research/uogw-data-quality.html
PDF version: https://www.aerostratospheric.com/research/uogw-data-quality.pdf

## Snapshot Evaluated: December 31, 2026

All metrics below were measured directly from the frozen v1.20.0 repository snapshot on December 31, 2026:
- Pipeline inventory: 32 GitHub Actions workflows, 21 Python scripts, 38 cataloged datasets, 31 registered sources, 2,199 layer JSON files.
- Daily snapshot continuity: 149 daily snapshots across 150 calendar days from August 4, 2026 through December 31, 2026 (99.33% continuity; 1 missing day on August 27, 2026).
- Global cities coverage (layers/ground/samples/cities-latest.json, 2026-12-31T12:47:50Z): 34 of 34 cities OK (100%), 34 of 34 complete across all 6 core variables (temperature_c, relative_humidity_pct, pressure_msl_hpa, wind_speed_ms, wind_direction_deg, weather_code), 34 of 34 with valid coordinates.
- NDBC marine coverage (layers/marine/ndbc/realtime-latest.json, 2026-12-31T15:46:59Z): 1,945 stations indexed; 8 sample buoys targeted; 6 returned observations; 4 of 6 reported non-null wave_height_m, water_temp_c, and wind_speed_ms.
- Station indexes: GHCN-Daily covers 133,041 stations across 218 countries; IGRA v2 covers 2,931 upper air stations.
- Anomaly screening (data/latest/anomaly-report.json, 2026-12-31T17:25:48Z): 34 cities scored over 7-day rolling baselines (max |z_pop| = 2.0025, max |z_mad| = 2.5856, 0 statistical flags); 2 marine absolute threshold watch flags (NDBC 46026 wave height 4.5 m, NDBC 46013 wave height 5.4 m).
- Health monitor (status/health.json, 2026-12-30T23:00:33Z): 11 of 11 monitored endpoints passed (6 critical, 5 non-critical).
- Stale feeds identified honestly:
  - layers/ground/casey/external/latest.json: 2026-09-12 (110 days stale)
  - layers/ground/casey/lightning/latest.json: 2026-10-23 (69 days stale)
  - layers/ground/casey/gmc-800/latest.json: 2026-11-29 (32 days stale; manual counter export)
  - layers/ground/casey/xsense/latest.json: 2026-12-03 (status/msds-xsense.json generated 2026-12-04T19:02:13Z; 28 days stale)
  - catalog/catalog.json updated field: lagged at 2026-11-02 prior to v1.20.0 because catalog-rebuild.yml updated status/last_update.json only; refreshed to 2026-12-31 in v1.20.0.
