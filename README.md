---
license: other
license_name: uogw-mixed-licenses
license_link: https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather/blob/main/layers/ATTRIBUTION.md
---
<p align="center">
  <img src="./aero.svg" alt="Aerostratospheric" width="280"/>
</p>

# Unified Open Global Weather (UOGW)

**An open atmospheric data commons for research — curated by [Aerostratospheric](https://www.midwestsds.com)**

[![License: mixed (see ATTRIBUTION)](https://img.shields.io/badge/license-first--party%20CC%20BY%204.0%20%C2%B7%20third--party%20own%20terms-lightblue.svg)](./layers/ATTRIBUTION.md)
[![Data Hub](https://img.shields.io/badge/Data%20Hub-midwestsds.com-00d4ff)](https://midwestsds.com/msds-data-hub.html)
[![Catalog](https://img.shields.io/badge/catalog-25%2B%20datasets-0a1628)](./catalog/catalog.json)
[![Anomaly detection](https://img.shields.io/badge/analytics-anomaly%20detection-orange)](./data/latest/anomaly-report.json)
[![Science analytics](https://img.shields.io/badge/analytics-science%20package-blue)](./data/latest/science-analytics.json)
[![Visuals](https://img.shields.io/badge/charts-°F-00d4ff)](./visuals/latest/)
[![Weekly report](https://img.shields.io/badge/reports-weekly-0ea5e9)](./reports/)
[![Contributing](https://img.shields.io/badge/contributing-welcome-8b5cf6)](./CONTRIBUTING.md)
[![UOGW version](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FMidwest-Stratospheric%2FUnified-Open-Global-Weather%2Fmain%2Fstatus%2Fversion-badge.json)](https://www.midwestsds.com/uogw.html)
[![Data freshness](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FMidwest-Stratospheric%2FUnified-Open-Global-Weather%2Fmain%2Fstatus%2Ffreshness-badge.json)](./status/last_update.json)
[![Contributors](https://img.shields.io/badge/contributors-UOGW-orange)](./CONTRIBUTORS.md)

**Product page:** https://www.midwestsds.com/uogw.html · [Changelog](https://www.midwestsds.com/uogw-changelog.html) · [Roadmap](https://www.midwestsds.com/uogw-roadmap.html) · [Contributors](https://www.midwestsds.com/uogw-contributors.html)  

**Start here:** [`science-package.json`](./data/latest/science-package.json) · [`science-analytics.json`](./data/latest/science-analytics.json) · [`hub-endpoints.json`](./data/latest/hub-endpoints.json) · [`docs/DATA_PACKAGES.md`](./docs/DATA_PACKAGES.md)  
**Data Hub:** https://midwestsds.com/msds-data-hub.html  
**Sibling GIR (hazards / open geospatial):** [aerostratospheric-defense-gir](https://github.com/Midwest-Stratospheric/aerostratospheric-defense-gir)

---

## Operation Canis Major

<img src="https://www.midwestsds.com/images/operation-canis-major-patch.png" alt="Operation Canis Major patch" width="120" align="right">

This project is part of [Operation Canis Major](https://www.midwestsds.com/operation-canis-major.html), often called Project Canis: Aerostratospheric's mission objective to provide open stratospheric and atmospheric research and data, unrestricted, to the public. Learn more: https://www.midwestsds.com/operation-canis-major.html

## What UOGW is

A **versioned, multi-layer discovery and sampling layer** for open atmospheric observations: ground, marine, upper-air, stratospheric/space, satellite/model, and first-party Aerostratospheric near-space flight products. Independent GitHub Actions keep indexes, science packages, anomaly reports, and °F charts fresh. UOGW does **not** replace agency systems of record; it organizes public access with attribution.

---

## Daily data packages

| Package | Path | Purpose |
|---------|------|---------|
| Science package | `data/latest/science-package.json` | Combined observations + summary |
| Science analytics | `data/latest/science-analytics.json` | Extremes, coverage, research flags |
| Anomaly report | `data/latest/anomaly-report.json` | Multi-method research screening |
| Hub endpoints | `data/latest/hub-endpoints.json` | Stable machine map for the Data Hub |
| Layer trees | `layers/` | Ground · Marine · Upper-air · … |
| Weekly status | `reports/weekly/` | Automated weekly roll-up |
| Charts | `visuals/latest/` | °F PNG gallery + markdown |

Full consumer guide: **[docs/DATA_PACKAGES.md](./docs/DATA_PACKAGES.md)**

---

## New open datasets (added 2026-11-02)

Updated daily by [`open-sources-daily.yml`](./.github/workflows/open-sources-daily.yml). Each layer README lists source, license, fields, units and cadence.

| Layer | Path | Source | License |
|---|---|---|---|
| Space weather: Kp, solar wind, X-ray flux, F10.7, geomagnetic/aurora summary | [`layers/space-weather/`](./layers/space-weather/) | NOAA SWPC | Public domain |
| Regional surface obs (KMTO, KLWV, KHUF) | [`layers/ground/regional/nws/`](./layers/ground/regional/) | NOAA/NWS | Public domain |
| Daily reanalysis, Casey + Birds IL | [`layers/ground/regional/open-meteo/`](./layers/ground/regional/) | Open-Meteo | CC BY 4.0 |
| Radiosonde soundings, Lincoln IL (ILX) | [`layers/upper-air/ilx-soundings/`](./layers/upper-air/ilx-soundings/) | NOAA NCEI IGRA | Public domain |
| UV index forecast, Casey | [`layers/atmosphere/uv-index/`](./layers/atmosphere/) | NOAA CPC / EPA | Public domain |
| Modeled ozone + air quality, Casey + Birds | [`layers/atmosphere/ozone/`](./layers/atmosphere/) | Open-Meteo (CAMS) | CC BY 4.0 |

---

## Built-in graphs and charts (°F)

### Global city temperatures

![Global city temperatures](./visuals/latest/global-city-temperatures.png)

Horizontal bar chart of current surface air temperature for each successful global city sample. Bars are sorted cold→hot; warmer colors mark heat (≥86°F / ≥95°F).

### City temperature map

![City temperature map](./visuals/latest/global-city-temp-map.png)

Scatter map of the same city samples by longitude/latitude, colored by temperature (°F).

### Casey, IL hourly temperature

![Casey hourly temperature](./visuals/latest/casey-hourly-temperature.png)

24-hour Open-Meteo model temperature trace for the Casey, Illinois grid point. Model data, not station observations. Weather data by Open-Meteo.com, CC BY 4.0.

### NDBC marine samples

![NDBC marine samples](./visuals/latest/ndbc-marine-samples.png)

NOAA NDBC buoy sample panel: wave height (meters) plus water and air temperature (°F).

### Global city relative humidity

![Global city humidity](./visuals/latest/global-city-humidity.png)

Relative humidity (%) for the same global city sample network.

### Anomaly severity

![Anomaly severity](./visuals/latest/anomaly-severity.png)

Count of UOGW research anomaly flags by severity (alert / watch / info). **Not** an NWS warning product.

#### Anomaly detection guide

| Severity | Meaning |
|----------|---------|
| **Alert** | Strong outlier vs thresholds or baseline (extreme heat/cold, \|z\| ≥ 3, very high waves). |
| **Watch** | Elevated interest — heat/cold, wind, low pressure, or \|z\| ≥ 2.5 vs the 7-day baseline. |
| **Info** | Lower urgency (hot + very dry, strong high, warm water sample). |

Methods: [`docs/ANOMALY_METHODS.md`](./docs/ANOMALY_METHODS.md) · [`visuals/ANOMALY_GUIDE.md`](./visuals/ANOMALY_GUIDE.md) · [`anomaly-report.json`](./data/latest/anomaly-report.json)

### Research cities daily Tmin / Tmax

![Research cities Tmin/Tmax](./visuals/latest/research-cities-tminmax.png)

### Daily summary card

![Daily summary card](./visuals/latest/daily-summary-card.png)

Full descriptions: [`visuals/CHART_DESCRIPTIONS.md`](./visuals/CHART_DESCRIPTIONS.md) · gallery: [`visuals/latest/CHARTS.md`](./visuals/latest/CHARTS.md)

---

## Feature highlights

| Area | What you get |
|------|----------------|
| Daily science package | Combined observations + summary |
| Science analytics | Extremes, coverage, heat-index flags |
| Anomaly detection | Threshold + multi-method z-scores (research only) |
| Charts automation | °F PNGs + markdown after data workflows |
| Hub endpoints map | `data/latest/hub-endpoints.json` |
| Health / rollback | Self-heal, alert PRs, rollback docs |
| Weekly status report | `reports/weekly/` via Actions |
| Six atmospheric layers | Ground → Flight (see `docs/Layers.md`) |
| 25+ cataloged datasets | `catalog/catalog.json` |

See [`docs/FEATURES.md`](./docs/FEATURES.md).

---

## Related open ecosystem

| Repository | Role |
|------------|------|
| [aerostratospheric-defense-gir](https://github.com/Midwest-Stratospheric/aerostratospheric-defense-gir) | Open-tier geospatial hazard / defense-adjacent GIR + daily exec reports |
| [msds-data](https://github.com/Midwest-Stratospheric/msds-data) | Casey Open-Meteo model weather series (Weather data by Open-Meteo.com, CC BY 4.0) + HAB flight packages |
| [International-Ground-Data-Repository](https://github.com/Midwest-Stratospheric/International-Ground-Data-Repository) | IGRA / international ground indexes |
| [x2griffon](https://github.com/Midwest-Stratospheric/x2griffon) | Payload platform |
| [non-human-biologics-research](https://github.com/Midwest-Stratospheric/non-human-biologics-research) | Non-human biologics research: open records for the AERO-554 non-human biologics study |

---

## Repository hygiene

| Doc | Purpose |
|-----|---------|
| [CONTRIBUTING.md](./CONTRIBUTING.md) | How to contribute (open/redistributable only) |
| [SECURITY.md](./SECURITY.md) | Vulnerability reporting |
| [docs/DATA_PACKAGES.md](./docs/DATA_PACKAGES.md) | Package map for consumers |
| [docs/FEATURES.md](./docs/FEATURES.md) | Feature catalog |
| [docs/Layers.md](./docs/Layers.md) | Layer definitions |

---

## License

UOGW contains both Aerostratospheric data and third-party data, so licensing is per source. Full list with terms links: [`layers/ATTRIBUTION.md`](./layers/ATTRIBUTION.md). This applies to `layers/`, `data/` and `snapshots/` here and on the Hugging Face mirror.

- **Aerostratospheric first-party data and documentation:** CC BY 4.0 ([`layers/LICENSE`](./layers/LICENSE)). This covers the GMC-800 radiation station, the X-Sense logger, flight products and docs.
- **Third-party layers keep their own terms:**
  - NOAA / NWS U.S. government data (NWS, NCEI GHCN-Daily and IGRA, NDBC, SWPC, NCEP GFS) is public domain: https://www.weather.gov/disclaimer
  - Open-Meteo data is CC BY 4.0 (https://open-meteo.com/en/license). This includes the Casey, Illinois daily/hourly series, which is **Open-Meteo model data, not observations from our station**. "Weather data by Open-Meteo.com, CC BY 4.0."
  - Copernicus CAMS air-quality data (via Open-Meteo) is under the Copernicus licence: https://apps.ecmwf.int/datasets/licences/copernicus/
  - Iowa Environmental Mesonet data is used per its terms: https://mesonet.agron.iastate.edu/disclaimer.php
  - NOAA/NASA satellite catalog metadata follows the provider's data policies.
- **KILCASEY47 station data** (`layers/ground/casey/wunderground/`): Licence: not yet specified for this layer; credit Aerostratospheric Fixed Weather Station KILCASEY47. Station data is provided to NOAA through the Citizen Weather Observer Program (CWOP) via KE9CFY.
- **Code** (scripts, workflows) is not licensed under CC BY 4.0.

---

## Citation

> Aerostratospheric (2026). Unified Open Global Weather (UOGW). https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather

Always cite upstream providers (Open-Meteo, NOAA NDBC, NOAA NCEI, NASA, etc.); see [`layers/ATTRIBUTION.md`](./layers/ATTRIBUTION.md).

---

Published by Aerostratospheric, Olney, Illinois. · launchcontrol@midwestsds.com · NASA GLOBE **GO-4VW9B** · Ham **KE9CFY**

<p align="center">
  <img src="./aero.svg" alt="Aerostratospheric" width="220"/>
</p>
