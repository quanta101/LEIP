# LEIP Initial Architecture

**Version:** 1.0  
**Status:** Proposed architecture

## 1. High-level components

```text
Official and reputable data sources
              |
              v
     Data acquisition scripts
              |
              v
     Raw source-file storage
              |
              v
 Cleaning, normalisation, validation
              |
              v
       PostgreSQL database
              |
              v
       FastAPI application
              |
              v
       React web frontend
              |
              v
     Public dashboards and charts
```

## 2. Proposed technologies

| Layer | Technology | Responsibility |
|---|---|---|
| Frontend | React | User interface and navigation |
| Styling | Tailwind CSS | Responsive visual system |
| Backend | Python + FastAPI | API and application logic |
| Database | PostgreSQL | Structured indicators, observations, and provenance |
| Data processing | Pandas + NumPy | Import, cleaning, validation, and analysis |
| Visualisation | Plotly | Interactive charts |
| Testing | Pytest plus frontend test tooling | Automated quality checks |
| Version control | Git + GitHub | Source history and collaboration |

## 3. Data architecture principles

- Preserve source files unchanged.
- Keep raw and processed data separate.
- Store source metadata independently from observations.
- Store indicator definitions independently from observations.
- Use explicit units, period types, and reference periods.
- Record source organisation, dataset/publication title, source URL or reference, publication date where known, retrieval date, and methodology notes.
- Do not merge series unless definitions, units, coverage, and frequency are compatible.
- Keep transformation steps reproducible.

## 4. Initial conceptual data model

### Indicator
Defines an economic measure: stable code, name, description, unit, subject area, and frequency/period conventions.

### Source
Identifies the organisation and source publication/dataset, including attribution and reuse notes.

### Dataset
Identifies an imported release or file, including source, publication date, retrieval date, file format, and processing status.

### Observation
Stores an indicator value for a reference period, with its source dataset, unit context, status, and any relevant notes.

The physical schema will be designed after inspecting real source datasets and their metadata.

## 5. API direction

Potential read-only endpoints:
- `GET /api/v1/indicators`
- `GET /api/v1/indicators/{code}`
- `GET /api/v1/indicators/{code}/observations`
- `GET /api/v1/sources`
- `GET /health`

Endpoint contracts and query parameters will be specified during backend design.

## 6. Deployment direction

The frontend, API, and PostgreSQL database may be deployed as separate services. Final providers will be selected after the application requirements, cost, data residency, and operational constraints are understood. No provider is assumed at this stage.
