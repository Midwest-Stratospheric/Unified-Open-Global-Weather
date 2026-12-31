# Outlier Handling and Quality Control in UOGW (v1.20.0)

This reference documents the exact quality control and outlier handling behavior implemented in Unified Open Global Weather (UOGW) release v1.20.0 (December 31, 2026). Every threshold and file reference below is verified directly against the repository codebase.

## 1. Core Design Principle: Preserve Raw Values, Flag Separately

UOGW never drops, overwrites, clamps, or interpolates raw observations during ingestion or screening. Raw observations are stored as received in layers/ and data/latest/. Screening results are written separately to data/latest/anomaly-report.json (schema uogw.anomaly_report.v2) and layers/analytics/anomalies-latest.json.

## 2. Missing Data Representation

Missing values are normalized to JSON null (None in Python) across ingestion scripts:
- IGRA v2 upper air (scripts/fetch_igra_ilx.py, lines 13 to 18): num(s, scale=1.0, missing=(-9999, -8888)) maps missing codes -9999 and -8888 to None.
- NDBC marine buoys (.github/workflows/ndbc-marine-daily.yml): converts NDBC MM tokens to None.
- xSense ground CSV (scripts/ingest_xsense_ground.py, lines 98 to 112): ignores empty strings, None, and nan before float() conversion.
- Global cities (.github/workflows/global-samples-daily.yml): records ok: true or ok: false per city; failed fetches are omitted from screening rather than interpolated.
- NWS regional observations (scripts/fetch_nws_observations.py): passes through NWS API JSON values directly (null when absent).

## 3. Absolute Threshold Screening

Configured in analytics/anomaly-thresholds.json and evaluated in .github/workflows/anomaly-detection-daily.yml (lines 56 to 69, 153 to 176, 245 to 264):

| Variable | Watch Threshold | Alert Threshold | Info Threshold | Source Scope |
|---|---|---|---|---|
| temperature_c (high) | >= 35 C | >= 40 C | none | 34 global cities |
| temperature_c (low) | <= -20 C | <= -30 C | none | 34 global cities |
| pressure_msl_hpa | <= 980 hPa | none | >= 1040 hPa | 34 global cities |
| wind_speed_ms | >= 15 m/s | >= 25 m/s | none | 34 global cities |
| dry_hot_compound | none | none | T >= 25 C and RH <= 10% | 34 global cities |
| wave_height_m | >= 4 m | >= 6 m | none | NDBC sample buoys |
| water_temp_c | none | none | >= 30 C | NDBC sample buoys |
| casey_diurnal_range_c | >= 20 C (requires >= 6 obs) | none | none | Casey, IL hourly |

## 4. Rolling Baseline Statistical Outlier Detection

Implemented in zscore_bundle(x, values) inside .github/workflows/anomaly-detection-daily.yml (lines 93 to 139 and 196 to 242). For each city, the workflow loads the last 7 daily observation files (hist_by_id[cid][-7:]) and requires len(vals) >= 2 and dispersion > 1e-6:
- Population z-score (z_pop): (x - mean) / pstdev. Primary trigger: |z_pop| >= 2.5 (watch), |z_pop| >= 3.0 (alert).
- Sample z-score (z_sample): (x - mean) / sample_stdev. Recorded for comparison only.
- Modified MAD z-score (z_mad): 0.6745 * (x - median) / MAD (Iglewicz and Hoaglin robust estimator). Triggers at |z_mad| >= 3.5 (watch), |z_mad| >= 5.0 (alert).
- Range normalized score (s_range): (x - mean) / (max - min + 1e-6). Diagnostic only.
- Percentile rank (percentile): Empirical rank percentage of x in baseline + today. Diagnostic only.

## 5. Relationship Between Anomaly Alerts and Outliers

Anomaly flags are research screening events, not official weather warnings and not destructive data cleaning rules. A flagged value may represent a genuine extreme weather event (such as 4.5 m and 5.4 m waves at NDBC buoys 46026 and 46013 on December 31, 2026) or a sensor outlier.

## 6. Checks Not Yet Implemented and Planned Improvements

The v1.20.0 codebase does not yet implement hard physical plausibility bounds at ingest, hourly rate of change spike checks, stuck sensor flatline checks, automated cross source reconciliation, or per observation inline QC flag fields. Planned improvements for future minor releases include adding non destructive plausibility flags, flatline detection on local ground stations, and staleness alerts inside status/health.json.
