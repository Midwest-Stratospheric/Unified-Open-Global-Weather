# UOGW Weekly Status Report — 2026-W50

**Generated:** 2026-12-07 23:31 UTC
**Curator:** Aerostratospheric
**Repository:** https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather
**Data Hub:** https://www.aerostratospheric.com/msds-data-hub.html

---

## Executive Snapshot

| Metric | Value |
|--------|-------|
| Catalog datasets | **38** |
| Global city samples (OK) | **34 / 34** |
| IGRA stations indexed | **2,931** |
| NDBC stations indexed | **1,945** |
| GHCN stations indexed | **133,041** |
| Casey hourly observations | **24** |
| NDBC realtime samples | **6** stations |
| Health checks | **11 / 11 OK** |
| Anomaly flags (research) | **5** (0 Alert · 4 Watch) |
| Pre-tornado Clark Co. score | **19 / 100 (Quiet)** |

---

## Surface Conditions (Global City Sample)

- **Temperature range:** 25.2 °F → **89.8 °F**
  Mean ≈ 55.6 °F · Median ≈ 53.5 °F
- Hottest sample: **Buenos Aires, AR** (89.8 °F)
- Coldest sample: **Anchorage, AK, US** (25.2 °F)

### Heat-Index Flags (research)

| City | T (°F) | RH % | Heat Index (°F) | Level |
|------|--------|------|-----------------|-------|
| Lagos, NG | 84.9 | 77 | **95.2** | extreme_caution |
| Bangkok, TH | 82.9 | 82 | **91.7** | extreme_caution |

---

## Local Midwest Focus — Casey, IL

- Daily range: 43.9 – 65.8 °F (mean 54.9 °F)
- NASA GLOBE registration: **GO-4VW9B**

### Pre-Tornado Research Score (Clark County)

- **Score:** 19 / 100 → **Quiet**
- **Disclaimer:** Research screening only. Not an NWS product.

---

## Anomaly Screening (Research Only)

| Severity | Count |
|----------|-------|
| Alert | 0 |
| Watch | 4 |
| Info | 1 |

Top flags:
- **Info** — Paris, FR: Very high MSLP >= 1040 hPa
- **Watch** — Anchorage, AK, US: Very low MSLP <= 980 hPa (example: 972 hPa deep low)
- **Watch** — Paris, FR: Robust MAD z-score |z|>=3.5
- **Watch** — Moscow, RU: Robust MAD z-score |z|>=3.5
- **Watch** — Istanbul, TR: Robust MAD z-score |z|>=3.5

Full details: `data/latest/anomaly-report.json` · `docs/ANOMALY_METHODS.md`

---

## System Health

- Overall health: **OK**
- Checks: 11/11 passed

---

## Citation

> Aerostratospheric (2026). Unified Open Global Weather (UOGW).
> https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather

Always cite upstream providers (Open-Meteo, NOAA NDBC / NCEI, NASA, etc.).

---

*Open atmosphere. Open archives. Midwest-made flight data for everyone.*
