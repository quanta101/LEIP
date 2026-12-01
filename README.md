# LEIP — Lesotho Economic Intelligence Platform

**Working project name:** Lesotho Economic Intelligence Platform (LEIP)  
**Public-facing brand:** To be decided later  
**Project status:** Phase 0 — Foundation  
**Initial scope:** Lesotho-first, public-facing economic information platform

## Mission

Make reliable economic information about Lesotho accessible, understandable, and useful through data visualisation, analysis, and technology.

## What LEIP will do

LEIP will bring selected economic indicators into one place, explain what they mean, show how they change over time, and make their sources and methodologies transparent.

The initial audience includes the general public, students, researchers, economists, journalists, and institutions.

## Initial release

The first release is intended to provide:
- An economic overview dashboard.
- GDP and economic growth indicators, where suitable source data is available.
- Inflation and consumer price information, where suitable source data is available.
- Imports, exports, and trade balance information, where suitable source data is available.
- Historical views and period selection.
- Plain-language indicator explanations.
- Visible source, unit, reference period, and update information.
- Dataset downloads as a later MVP enhancement.

The actual first-release indicators will be confirmed after inspecting source datasets. LEIP will not fabricate missing values or imply that old data is current.

## Proposed technology

- Frontend: React and Tailwind CSS
- Backend: Python and FastAPI
- Database: PostgreSQL
- Data processing: Pandas and NumPy
- Visualisation: Plotly
- Backend testing: Pytest
- Version control: Git and GitHub

## Repository structure

```text
frontend/       React application (to be scaffolded)
backend/        FastAPI application (to be scaffolded)
data/raw/       Original source files; do not edit manually
data/processed/ Cleaned, validated outputs
docs/           Project and technical documentation
scripts/        Data and maintenance scripts
```

## Project principles

1. Prefer authoritative, traceable sources.
2. Preserve source files and record their provenance.
3. Record units, periods, definitions, methodology, and publication dates.
4. Distinguish official statistics from international estimates and other sources.
5. Never silently fill missing values or combine incompatible series.
6. Make charts understandable and accessible.
7. Test data transformations and application behaviour.
8. Respect source terms, data licences, and copyright.
9. Keep the first release focused; add advanced analytics only when the data supports them.

## Current status

Phase 0 is establishing the project charter, requirements, architecture, data standards, and repository structure. No production application or verified dataset is included yet.

See [`docs/`](docs/) for the project documentation.
