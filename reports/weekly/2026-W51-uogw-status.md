# UOGW Weekly Status Report — 2026-W51

**Generated:** 2026-12-15 07:16 UTC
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
| Anomaly flags (research) | **2** (0 Alert · 1 Watch) |
| Pre-tornado Clark Co. score | **27 / 100 (Elevated)** |

---

## Surface Conditions (Global City Sample)

- **Temperature range:** 11.8 °F → **82.9 °F**
  Mean ≈ 53.4 °F · Median ≈ 52.0 °F
- Hottest sample: **Lagos, NG** (82.9 °F)
- Coldest sample: **Beijing, CN** (11.8 °F)

### Heat-Index Flags (research)

| City | T (°F) | RH % | Heat Index (°F) | Level |
|------|--------|------|-----------------|-------|
| Lagos, NG | 82.9 | 92 | **95.1** | extreme_caution |
| Bangkok, TH | 81.9 | 86 | **90.1** | extreme_caution |

---

## Local Midwest Focus — Casey, IL

- Daily range: 27.3 – 38.3 °F (mean 33.3 °F)
- NASA GLOBE registration: **GO-4VW9B**

### Pre-Tornado Research Score (Clark County)

- **Score:** 27 / 100 → **Elevated**
- **Disclaimer:** Research screening only. Not an NWS product.

---

## Anomaly Screening (Research Only)

| Severity | Count |
|----------|-------|
| Alert | 0 |
| Watch | 1 |
| Info | 1 |

Top flags:
- **Watch** — Reykjavik, IS: Very low MSLP <= 980 hPa (example: 972 hPa deep low)
- **Info** — Beijing, CN: Very high MSLP >= 1040 hPa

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
