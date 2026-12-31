# UOGW Weekly Status Report — 2026-W49

**Generated:** 2026-11-30 23:04 UTC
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
| Anomaly flags (research) | **5** (3 Alert · 2 Watch) |
| Pre-tornado Clark Co. score | **19 / 100 (Quiet)** |

---

## Surface Conditions (Global City Sample)

- **Temperature range:** 9.3 °F → **88.5 °F**
  Mean ≈ 56.5 °F · Median ≈ 52.9 °F
- Hottest sample: **Buenos Aires, AR** (88.5 °F)
- Coldest sample: **Anchorage, AK, US** (9.3 °F)

### Heat-Index Flags (research)

| City | T (°F) | RH % | Heat Index (°F) | Level |
|------|--------|------|-----------------|-------|
| Lagos, NG | 82.0 | 87 | **90.6** | extreme_caution |

---

## Local Midwest Focus — Casey, IL

- Daily range: 39.6 – 48.4 °F (mean 45.3 °F)
- NASA GLOBE registration: **GO-4VW9B**

### Pre-Tornado Research Score (Clark County)

- **Score:** 19 / 100 → **Quiet**
- **Disclaimer:** Research screening only. Not an NWS product.

---

## Anomaly Screening (Research Only)

| Severity | Count |
|----------|-------|
| Alert | 3 |
| Watch | 2 |
| Info | 0 |

Top flags:
- **Alert** — Rome, IT: Robust MAD z-score |z|>=5 (outlier-resistant)
- **Alert** — Moscow, RU: Robust MAD z-score |z|>=5 (outlier-resistant)
- **Watch** — Cairo, EG: Robust MAD z-score |z|>=3.5
- **Alert** — Lagos, NG: Robust MAD z-score |z|>=5 (outlier-resistant)
- **Watch** — Bangkok, TH: Robust MAD z-score |z|>=3.5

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
