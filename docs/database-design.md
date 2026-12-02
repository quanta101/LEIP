# LEIP Database Design

**Project:** Lesotho Economic Intelligence Platform (LEIP)
**Document:** Database Design Specification
**Version:** 1.1
**Status:** Revised initial design
**Date:** 2 December 2026

---

## 1. Purpose

This document defines the initial relational database architecture for LEIP.

The database will store structured economic indicators and observations while preserving their original sources, dataset identities, publication releases, methodologies, units, reference periods and statistical dimensions.

The design prioritises:

- Data integrity and accuracy.
- Traceability to original statistical publications.
- Support for different economic data frequencies.
- Historical publication and revision management.
- Multidimensional economic observations.
- Extensibility across different statistical domains.

The physical implementation will use PostgreSQL and SQLAlchemy.

## 2. Architectural principles

The database will distinguish between:

1. The organisation publishing information.
2. The underlying statistical dataset.
3. A particular release of that dataset.
4. The economic indicator being measured.
5. Individual observations.
6. The dimensions describing those observations.

These concepts must remain separate because a statistical series can be republished, revised, expanded or presented using different classifications over time.

## 3. Core entities

### 3.1 Source

Represents the organisation responsible for publishing or supplying economic information.

Examples:
- Bureau of Statistics (BOS).
- Central Bank of Lesotho (CBL).
- World Bank.

Initial attributes:

| Attribute | Description |
|---|---|
| id | Unique source identifier |
| name | Official organisation name |
| abbreviation | Common abbreviation |
| website_url | Official website |
| description | Description of the source |
| created_at | Record creation timestamp |
| updated_at | Last modification timestamp |

One source can publish many datasets.

### 3.2 Dataset

Represents an underlying statistical series or collection of related statistics.

Examples:
- Lesotho National Accounts.
- Consumer Price Statistics.
- Foreign Trade Statistics.

A dataset is not an individual publication. It identifies the statistical series across multiple publication releases.

Initial attributes:

| Attribute | Description |
|---|---|
| id | Unique dataset identifier |
| source_id | Responsible publishing source |
| code | Stable LEIP dataset identifier |
| title | Dataset name |
| description | Dataset description |
| frequency | Expected publication frequency |
| default_unit | Default measurement unit, if applicable |
| methodology | General methodological description |
| classification | Statistical classification, where applicable |
| created_at | Record creation timestamp |
| updated_at | Last modification timestamp |

A dataset can have multiple releases.

### 3.3 Dataset Release

Represents a particular publication, extraction or vintage of a dataset.

Examples:
- Quarterly National Accounts, First Quarter 2026.
- CPI Statistical Report, October 2026.
- Annual Foreign Trade Statistics Report 2025.

Each release preserves the information as published or acquired at that point in time.

Initial attributes:

| Attribute | Description |
|---|---|
| id | Unique release identifier |
| dataset_id | Parent dataset |
| release_code | Internal release identifier |
| title | Publication title |
| publication_date | Date published |
| reference_start | Beginning of covered reference period |
| reference_end | End of covered reference period |
| source_url | Original publication location |
| original_file_path | Location of preserved source file |
| checksum | Hash identifying the acquired file |
| methodology_version | Methodology applicable to this release |
| classification_version | Classification applicable to this release |
| status | Acquisition and validation status |
| created_at | Record creation timestamp |

A new publication must create a new release record rather than silently replacing the previous publication.

### 3.4 Indicator

Represents an economic concept that users can explore.

Examples:
- Gross Domestic Product.
- Real GDP Growth.
- Consumer Price Index.
- Annual Inflation Rate.
- Merchandise Imports.
- Merchandise Exports.
- Trade Balance.

Initial attributes:

| Attribute | Description |
|---|---|
| id | Unique indicator identifier |
| code | Stable internal indicator code |
| name | Indicator name |
| description | Explanation of what is measured |
| category | Economic category |
| default_unit | Preferred presentation unit |
| definition | Formal statistical definition |
| created_at | Record creation timestamp |
| updated_at | Last modification timestamp |

An indicator represents the concept being measured, not an individual published value.

An indicator can appear in multiple datasets and releases.

### 3.5 Observation

Represents one measured economic value for a specific indicator, dataset release and reference period.

Examples:
- October 2026 annual inflation: 3.5%.
- 2024 GDP at constant prices: 21,789, subject to confirmation of the annual dataset's unit scale.
- 2026 Q2 merchandise imports: M8,052.6 million.

Initial attributes:

| Attribute | Description |
|---|---|
| id | Unique observation identifier |
| indicator_id | Indicator being measured |
| release_id | Dataset release containing the value |
| period_start | Beginning of reference period |
| period_end | End of reference period |
| period_label | Original or display period label |
| value | Numeric observation |
| unit | Unit applicable to this observation |
| status | Final, provisional, estimated or other |
| source_reference | Page, table or section in original publication |
| notes | Relevant qualifications |
| created_at | Record creation timestamp |
| updated_at | Last modification timestamp |

Observation values must use an appropriate precise numeric database type.

Missing values must never be silently converted to zero.

Each observation belongs to a specific publication release. This allows LEIP to preserve different published vintages of the same statistical period.

### 3.6 Dimension and Dimension Member

Dimensions describe the categories associated with an observation.

Examples:

| Dimension | Possible members |
|---|---|
| Industry | Agriculture, Manufacturing, Construction |
| Country | South Africa, China, United States |
| Commodity | Clothing, Diamonds, Mineral fuels |
| Trade flow | Imports, Exports |
| Price basis | Current prices, Constant prices |
| Adjustment | Seasonally adjusted, Not seasonally adjusted |

The initial design uses two entities:

**Dimension**

| Attribute | Description |
|---|---|
| id | Unique dimension identifier |
| code | Dimension code |
| name | Dimension name |
| description | Explanation of the dimension |

**Dimension Member**

| Attribute | Description |
|---|---|
| id | Unique member identifier |
| dimension_id | Parent dimension |
| code | Member code |
| name | Member name |
| parent_id | Optional parent member for hierarchical classifications |
| classification_version | Applicable classification version, if relevant |

This supports hierarchical structures such as industries grouped into broader economic sectors.

### 3.7 Observation Dimension

This is an association entity linking observations to their dimension members.

An observation can have multiple dimensions.

For example, a foreign trade observation might have:

- Country: South Africa.
- Commodity: Clothing.
- Trade flow: Exports.

The association entity allows LEIP to query and filter observations across multiple categories without creating separate observation tables for each statistical domain.

## 4. Entity relationships

The initial relationships are:

- One source can publish many datasets.
- One dataset belongs to one source.
- One dataset can have many releases.
- One release belongs to one dataset.
- One release can contain many observations.
- One indicator can have many observations.
- One observation belongs to one indicator and one release.
- One observation can have many dimension assignments.
- One dimension can have many dimension members.
- One dimension member can be associated with many observations.

Indicators and datasets are related through their observations.

The relationship between observations and dimension members is many-to-many through the Observation Dimension association.

## 5. Revision management

Statistical publications frequently revise previously published values.

LEIP will preserve each publication release and its observations independently.

For example:

- Release A publishes GDP for 2024.
- Release B later revises GDP for 2024.
- Both values remain traceable to their respective publications.

The database must support:

- Original published values.
- Revised published values.
- Publication dates.
- Dataset release identifiers.
- Revision reasons, where available.
- Identification of superseded releases.

A later publication must not silently overwrite an earlier observation.

LEIP can subsequently introduce an explicit revision-event entity if more detailed revision tracking is required.

## 6. Data integrity and statistical provenance

Every economic value must remain traceable to its original publication or documented calculation.

The database must preserve:

- Publishing source.
- Dataset identity.
- Publication release.
- Reference period.
- Measurement unit.
- Statistical methodology.
- Classification system and version.
- Observation status.
- Source document reference.
- Validation status.

LEIP-published calculations must be distinguishable from values directly published by statistical authorities.

No observation may be silently altered to reconcile conflicting publications.

## 7. Database constraints

The implementation must enforce:

1. Unique source identifiers.
2. Unique dataset codes.
3. Unique release identifiers within their datasets.
4. Unique indicator codes.
5. Valid foreign-key relationships.
6. Valid reference periods.
7. Explicit units for recorded observations.
8. Numeric observation values.
9. Compatible dataset frequencies and observation periods.
10. Valid dimension-to-member relationships.
11. Protection against duplicate observations within the same release, indicator, period and dimensional combination.

The observation uniqueness rule must account for all dimension assignments rather than relying only on indicator and period.

## 8. Initial PostgreSQL implementation

The first implementation will use SQLAlchemy ORM models.

Proposed structure:

```text
backend/
â””â”€â”€ app/
    â”œâ”€â”€ models/
    â”‚   â”œâ”€â”€ __init__.py
    â”‚   â”œâ”€â”€ source.py
    â”‚   â”œâ”€â”€ dataset.py
    â”‚   â”œâ”€â”€ dataset_release.py
    â”‚   â”œâ”€â”€ indicator.py
    â”‚   â”œâ”€â”€ observation.py
    â”‚   â”œâ”€â”€ dimension.py
    â”‚   â””â”€â”€ observation_dimension.py
    â”œâ”€â”€ core/
    â”œâ”€â”€ api/
    â”œâ”€â”€ ingestion/
    â”œâ”€â”€ schemas/
    â””â”€â”€ services/
```

PostgreSQL will be the primary relational database.

SQLAlchemy will manage models and relationships.

Alembic will manage database migrations.

## 9. Implementation sequence

The initial database milestone will implement:

1. Source model.
2. Dataset model.
3. Dataset Release model.
4. Indicator model.
5. Observation model.
6. Dimension and Dimension Member models.
7. Observation Dimension association.
8. Relationships and constraints.
9. Database connection configuration.
10. Initial database migrations.
11. Automated model and database tests.

## 10. Outstanding design decisions

The following matters require further investigation:

- Standardised unit management and conversion rules.
- Detailed classification version management.
- How multidimensional uniqueness constraints will be enforced.
- How LEIP-calculated indicators will be stored and distinguished.
- Revision-event tracking.
- Source licensing and redistribution permissions.
- Treatment of seasonal adjustment and statistical methodology changes.

These decisions must be resolved using actual datasets and their methodological requirements.

## 11. Design principle

**Every economic value in LEIP must be explainable, traceable and reproducible.**

The database must never sacrifice statistical integrity for convenience or visual presentation.
