# Contributing to Unified Open Global Weather (UOGW)

Thank you for interest in the open multi-layer atmospheric commons.

## Scope

UOGW indexes and samples **public, redistributable** atmospheric data (ground, marine, upper-air, stratospheric, satellite/model, and MSDS flight products). We do not accept proprietary, restricted, or non-redistributable bulk archives into this tree.

## Ways to contribute

1. **Catalog / source suggestions**: Propose additional open authority endpoints with license and attribution notes.
2. **Bug reports**: Broken latest pointers, failed workflows, chart errors: open an issue with timestamps and paths.
3. **Scripts & docs**: Improvements to ingest, anomaly methods, heal/rollback, or documentation.
4. **Attribution**: Corrections to upstream credits in catalog or docs.
5. **Data QA**: Check files, snapshots, or endpoints for outliers, gaps, stale feeds, or mismatches between sources, and file a QA report.

## Issue templates

Pick the template that fits when you [open an issue](https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather/issues/new/choose):

- **Bug report** for something broken, missing, or wrong.
- **Feature request** for a new layer, product, chart, or improvement.
- **Data request** for a dataset, time range, format, or source you need.
- **QA report** for a data quality check, including checks that passed.

Questions and ideas that are not issues can go in [Discussions](https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather/discussions) once Discussions is enabled, or in the [data collaboration thread](https://github.com/Midwest-Stratospheric/Unified-Open-Global-Weather/issues/3).

## Contributor credit

Contributors are credited by name and role (quality assurance, data, code, documentation) in [CONTRIBUTORS.md](./CONTRIBUTORS.md), in release notes, and on https://www.midwestsds.com/uogw-contributors.html. Credit is added when a contribution is recorded in this repository and the contributor agrees to be named. Each issue template has an optional field for the name you want credited.

## Release cadence

- Data layers refresh daily through GitHub Actions.
- Weekly release packages are published every Monday by `weekly-release.yml`.
- A monthly product release is published on the 1st of each month by `monthly-release.yml`. It rebuilds [CHANGELOG.md](./CHANGELOG.md) from conventional commits and bumps the version in `CITATION.cff`, `codemeta.json`, and `.zenodo.json`.

## Development notes

- Prefer Python 3.10+ and minimal dependencies where possible.
- Do not commit API keys or secrets; use GitHub Actions secrets.
- Keep layer boundaries clear (`layers/`, `data/latest/`, `catalog/`, `status/`).
- Commit message style: `feat:`, `fix:`, `docs:`, `chore:`. Conventional commit prefixes are used to build the changelog.

## Pull requests

Describe what changed and why. Call out any new external dependency or license impact. Confirm contributions stay within open/redistributable bounds.

## Code of conduct

Be respectful. This is a research commons focused on transparent, versioned open atmosphere data.

## License

Contributions are expected under terms compatible with the repository’s open licensing and upstream attribution requirements (see README and catalog). CC BY 4.0 is used for many derived science products; always retain upstream provider terms.
