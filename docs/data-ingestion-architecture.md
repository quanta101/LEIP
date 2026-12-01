# LEIP Data Ingestion Architecture

## Document Control

| Field | Value |
|---|---|
| Project | Lesotho Economic Intelligence Platform (LEIP) |
| Document | Data Ingestion Architecture |
| Version | 1.0 |
| Date | 2026-12-01 |
| Status | Initial architecture |
| Owner | LEIP Project |

---

## 1. Purpose

This document defines the architecture and engineering principles governing how economic data enters LEIP.

The ingestion system must collect, preserve, extract, transform, validate and prepare economic data for controlled use by the platform.

The system must preserve source provenance and prevent unverified or inconsistent data from being presented as authoritative.

## 2. Architectural Principles

The ingestion system will follow these principles:

1. Source preservation: original source files must remain unchanged.
2. Traceability: every observation must be traceable to its source and processing history.
3. Reproducibility: transformations must be documented and repeatable.
4. Data integrity: missing values must never silently become zero.
5. Explicit units: every dataset and observation must have clearly defined units where applicable.
6. Methodological consistency: observations from incompatible methodologies must not be silently combined.
7. Validation before publication: data must pass defined quality checks before being approved for public use.
8. Separation of concerns: extraction, transformation, validation, storage and API delivery must remain separate responsibilities.
9. Idempotency: rerunning an ingestion process must not create duplicate observations.
10. Transparency: estimates, revisions, provisional values and calculated indicators must be identifiable.

## 3. High-Level Architecture

The ingestion process follows this sequence:

Official Data Sources
    |
    v
Source Acquisition
    |
    v
Raw Data Storage
    |
    v
Extraction
    |
    v
Transformation and Standardisation
    |
    v
Data Quality Validation
    |
    +---- Failed or unresolved ----> Quarantine
    |
    v
Approval
    |
    v
PostgreSQL
    |
    v
FastAPI
    |
    v
LEIP Frontend

Each stage must have a clearly defined input, output and responsibility.

## 4. Data Sources

The initial source institutions are:

| Institution | Primary role |
|---|---|
| Bureau of Statistics (BOS) | Official national statistics, GDP, CPI and foreign trade |
| Central Bank of Lesotho (CBL) | Monetary, financial and external-sector statistics |
| World Bank | Supplementary international development and economic datasets |

BOS is the preferred source for relevant official national statistics.

World Bank observations must retain their own attribution and methodology. They must not silently replace BOS observations.

Source permissions and redistribution conditions must be considered before public presentation or redistribution.

## 5. Source Acquisition

Source acquisition is responsible for obtaining source material and recording its provenance.

Supported source formats will initially include:

- CSV
- XLSX
- XLS
- PDF
- Other structured formats where justified

Every acquired source file should have an associated source record containing:

- Source institution
- Publication title
- Publication date, where available
- Reference period
- Original filename
- Acquisition date
- Source URL or documented acquisition method
- File format
- File checksum
- Licensing or reuse status
- Relevant notes

The checksum will help identify whether a source file has changed between acquisitions.

Automated downloading will only be introduced where the source provides a sufficiently stable and permitted method.

## 6. Raw Data Storage

Original source files must be preserved without modification.

The raw storage layer is the evidence record for subsequent processing.

Rules:

- Never overwrite an original source file.
- Preserve the original filename where practical.
- Record a checksum for integrity verification.
- Keep source files separate from extracted and processed data.
- Do not commit source files containing restricted or copyrighted material to the public Git repository.
- Record replacement publications as new source versions.

Proposed structure:

data/
    raw/
        bos/
            gdp/
            cpi/
            foreign-trade/
        cbl/
        world-bank/
    processed/
        staging/
        validated/
        quarantine/

Raw data is immutable from the perspective of the ingestion pipeline. Corrections must create new processing outputs rather than alter the source.

## 7. Extraction Layer

Extraction converts source material into structured records.

Examples:

- Reading Excel worksheets and tables.
- Parsing CSV files.
- Extracting tables from PDF publications.
- Identifying reporting periods and units.
- Capturing source table and page references.

Extraction must not silently change the meaning, scale or classification of source values.

Where automated extraction is unreliable, manual extraction may be used with a documented procedure and verification.

Each extraction output must retain a reference to its source file and relevant table, worksheet or page.

## 8. Transformation and Standardisation

Transformation prepares extracted records for consistent storage and analysis.

Responsibilities include:

- Standardising date and period representations.
- Normalising field names.
- Recording units and currencies.
- Mapping classifications where definitions are compatible.
- Handling numeric formats.
- Recording calculated values separately from published values.
- Applying documented unit conversions where justified.

Original source values must be retained.

A transformation must record:

- Transformation identifier or version.
- Input dataset and source version.
- Transformation date.
- Description of the operation.
- Output dataset or records.
- Relevant assumptions.

No interpolation, estimation, unit conversion or classification mapping may occur silently.

## 9. Data Quality and Validation

Every dataset must pass defined validation checks before approval.

Initial validation categories:

### 9.1 Structural checks
- Required columns are present.
- Data types are valid.
- Periods are correctly represented.
- Dataset metadata is complete.

### 9.2 Completeness checks
- Missing observations are identified.
- Expected reporting periods are assessed.
- Missing values are not converted to zero.

### 9.3 Integrity checks
- Duplicate observations are detected.
- Numeric values are checked for invalid formats.
- Units are recorded.
- Periods are checked for consistency.

### 9.4 Statistical checks
- Totals are compared with component sums where appropriate.
- Published growth rates are compared with independently calculated rates.
- Quarterly and annual values are reconciled where methodologies permit.
- Unusual movements are flagged for investigation.

### 9.5 Provenance checks
- Source institution is identified.
- Publication or source file is recorded.
- Reference period is known.
- Methodology and classification are documented where available.
- Reuse conditions are assessed.

A failed check must produce a recorded validation result. It must not silently discard or alter an observation.

## 10. Data Approval States

Datasets and observations must have an explicit status.

| Status | Meaning |
|---|---|
| Acquired | Source material has been obtained |
| Extracted | Structured records have been produced |
| Preliminary | Initial checks have been performed |
| Validated | Defined quality checks have passed |
| Approved | Authorised for its intended platform use |
| Quarantined | Unresolved issues prevent normal use |
| Superseded | Replaced by a newer source or version |

Approval applies to a defined intended use. A dataset may be suitable for development and testing without being approved for public statistical presentation.

Unresolved observations must remain traceable.

## 11. Storage Architecture

PostgreSQL will be the primary structured database.

The logical data model will distinguish between:

### Source
Identifies the institution or organisation that publishes the data.

### Dataset
Describes a particular statistical series or collection of observations.

### Source File
Records the original publication or file from which data was obtained.

### Observation
Stores an individual statistical value and its reference period.

### Transformation
Records processing operations applied to extracted data.

### Validation Result
Records quality checks, outcomes and identified issues.

The physical database schema will be designed after the source datasets and their actual structures have been examined.

The design must support different frequencies, classifications, units and methodological versions.

## 12. API Delivery

FastAPI will expose approved data through versioned endpoints.

Initial planned endpoints:

| Endpoint | Purpose |
|---|---|
| GET /api/v1/indicators | List available indicators |
| GET /api/v1/indicators/{code} | Retrieve indicator metadata |
| GET /api/v1/indicators/{code}/observations | Retrieve observations |
| GET /api/v1/sources | List data sources |
| GET /health | Check API availability |

API responses should include relevant metadata such as:

- Indicator name and code.
- Reference period.
- Value and unit.
- Frequency.
- Source.
- Dataset status.
- Provisional or estimate flags where applicable.

The API must not expose quarantined observations as approved public data.

## 13. Initial Implementation Strategy

Implementation will proceed incrementally.

### Stage 1: Engineering foundation
- Establish the Python backend environment.
- Define configuration and dependency management.
- Establish logging and error handling.
- Create the ingestion package structure.

### Stage 2: Data contracts
- Define source, dataset and observation metadata.
- Define common period and unit representations.
- Establish validation result structures.

### Stage 3: First ingestion workflow
- Use the available CPI historical series as the initial candidate.
- Preserve its original source material.
- Extract and standardise observations.
- Validate records against documented expectations.
- Keep unresolved issues visible.

### Stage 4: Database integration
- Design and implement the PostgreSQL schema.
- Store dataset metadata and approved observations.
- Maintain source and transformation relationships.

### Stage 5: API integration
- Implement the initial FastAPI endpoints.
- Test filtering and retrieval.
- Verify that approval status and provenance are retained.

### Stage 6: Additional datasets
- Extend the ingestion system to GDP and foreign trade.
- Add source-specific extraction and validation procedures.
- Support additional sources when justified.

## 14. Testing Strategy

The ingestion system must have automated tests covering:

- Valid and invalid source records.
- Missing values.
- Duplicate observations.
- Invalid periods.
- Unit handling.
- Transformation correctness.
- Repeated ingestion and duplicate prevention.
- Validation failures.
- Database persistence.
- API responses.

Tests must use controlled fixtures and must not depend on fabricated economic observations being presented as real data.

## 15. Security and Operational Considerations

- Store credentials in environment variables.
- Never commit secrets to Git.
- Keep raw source files outside the public repository unless redistribution is explicitly permitted.
- Use controlled database access.
- Log ingestion failures and validation outcomes.
- Avoid logging credentials or sensitive connection details.
- Back up the database and important source records.

## 16. Initial Dataset Selection

The CPI historical series is the first ingestion candidate.

Dataset ID: LEIP-CPI-HIST-001

Its current validation status is preliminary.

The October 2026 CPI report provides an official reference for checking selected historical-series calculations.

The initial workflow will preserve the original observations and distinguish:

- BOS-published CPI index values.
- BOS-published inflation rates.
- LEIP-calculated inflation rates.
- Unresolved or unverified observations.

The CPI dataset must not be treated as fully approved merely because the ingestion software processes it successfully.

## 17. Outstanding Architectural Decisions

The following decisions remain open until implementation requirements are clearer:

- Final physical PostgreSQL schema.
- Exact observation versioning strategy.
- Automated source acquisition mechanisms.
- PDF extraction tooling.
- Dataset-specific validation thresholds.
- Database deployment and hosting.
- Data retention and backup policy.

These decisions must be documented as the system develops.

## 18. Definition of Completion

The initial ingestion foundation will be considered complete when:

1. Source files can be registered and preserved.
2. Structured records can be extracted.
3. Transformations are reproducible and documented.
4. Validation results are recorded.
5. Failed records can be quarantined.
6. Approved observations can be stored in PostgreSQL.
7. Source provenance can be retrieved.
8. Automated tests cover the critical workflow.
9. The API can serve approved observations with their metadata.

---

**End of document**
