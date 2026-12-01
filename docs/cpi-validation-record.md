# LEIP CPI Data Validation Record

## Document Control

| Field | Value |
|---|---|
| Document ID | LEIP-DQ-CPI-001 |
| Project | Lesotho Economic Intelligence Platform (LEIP) |
| Indicator | Consumer Price Index (CPI) / Inflation |
| Dataset ID | LEIP-CPI-HIST-001 |
| Validation date | 2026-12-01 |
| Version | 1.0 |
| Status | Preliminary validation completed; production approval pending |
| Primary source | Bureau of Statistics (BOS), Lesotho |

---

## 1. Purpose

This document records the initial validation of the monthly Consumer Price Index (CPI) historical series intended for use in LEIP.

The purpose is to establish whether the available observations are sufficiently documented, internally consistent and methodologically comparable for use in an economic data platform.

The validation distinguishes between:

- Original observations published by BOS.
- Inflation rates officially reported by BOS.
- Inflation rates independently calculated by LEIP.
- Outstanding data quality and provenance questions.

A successful numerical reconciliation does not, by itself, constitute full approval for production use.

## 2. Source Description

### 2.1 Historical CPI extraction

| Attribute | Recorded information |
|---|---|
| Dataset ID | LEIP-CPI-HIST-001 |
| Publisher | Bureau of Statistics, Lesotho |
| Indicator | National Consumer Price Index |
| Frequency | Monthly |
| Available coverage | September 2025 - October 2026 |
| Number of monthly periods | 14 |
| Index reference period | 2022 = 100, subject to confirmation against the original historical file |
| Classification | COICOP |
| Population | Private households in Lesotho |
| Data format received | Tab-separated text extraction |
| Validation status | Preliminary |

The supplied historical extraction contains overall CPI observations and category-level information, including food, transport, housing and other expenditure categories.

The original observations must be preserved. Any cleaned or transformed version must be stored separately.

### 2.2 Official reference publication

| Attribute | Value |
|---|---|
| Publisher | Bureau of Statistics, Lesotho |
| Publication | Consumer Price Index, October 2026 |
| Statistical Report | No. 30:2026 |
| Reference month | October 2026 |
| Publication frequency | Monthly |
| Index reference period | 2022 = 100 |
| Classification | COICOP |

The report explains that the CPI covers household expenditure on goods and services in Lesotho. It uses expenditure weights reflecting the 2017/2018 Household Budget Survey.

The index is rebased so that the average of 2022 equals 100.

## 3. Official Methodology

The following methodology is documented by BOS:

- The CPI measures changes in the prices of goods and services consumed by private households.
- The annual inflation rate compares the all-items CPI for a month with the same month in the previous year.
- Expenditure weights are used to aggregate individual categories.
- The weights reflect the 2017/2018 Household Budget Survey.
- The index reference period is 2022 = 100.
- Expenditure categories follow the COICOP classification.

LEIP must preserve the official classification and published weights when storing category-level observations.

Do not aggregate parent categories together with their child categories, as this would result in double counting.

## 4. Numerical Reconciliation

The October 2026 BOS report publishes the following overall CPI index values:

| Reference month | Overall CPI |
|---|---:|
| October 2025 | 118.81 |
| September 2026 | 121.87 |
| October 2026 | 123.02 |

BOS reports:

- Annual inflation in October 2026: 3.5%.
- Monthly inflation in October 2026: 0.9%.

### 4.1 Independent annual inflation calculation

Formula:

Annual inflation (%) = ((Current month CPI / Same month previous year CPI) - 1) * 100

Calculation:

((123.02 / 118.81) - 1) * 100 = 3.544%

Rounded to one decimal place:

3.5%

Result: Matches the BOS published annual inflation rate.

### 4.2 Independent monthly inflation calculation

Formula:

Monthly inflation (%) = ((Current month CPI / Previous month CPI) - 1) * 100

Calculation:

((123.02 / 121.87) - 1) * 100 = 0.944%

Rounded to one decimal place:

0.9%

Result: Matches the BOS published monthly inflation rate.

### 4.3 Reconciliation summary

| Measure | LEIP calculation | BOS publication | Result |
|---|---:|---:|---|
| Annual inflation, October 2026 | 3.544% | 3.5% | Match after rounding |
| Monthly inflation, October 2026 | 0.944% | 0.9% | Match after rounding |

The calculations independently reproduce the published BOS rates to one decimal place.

The original index values and their precision must be retained. Rounded percentages must not replace the underlying observations.

## 5. Data Quality Findings

### Finding 1: Limited historical coverage

The available historical extraction covers September 2025 to October 2026, representing 14 monthly observations.

This is insufficient for a meaningful long-term inflation history.

Action:
- Investigate whether BOS can provide a longer monthly CPI series.
- Target at least five years of monthly observations if available.
- Do not imply that the current extraction represents a complete historical CPI series.

### Finding 2: Different reference months

The historical extraction previously supplied contains an overall CPI value of 118.78 for September 2025.

The October 2026 BOS report publishes 118.81 for October 2025.

These values refer to different months and must not be treated as a direct discrepancy.

Action:
- Match observations using their actual reference month.
- Verify the historical extraction's September 2025 value against the corresponding September 2025 BOS publication.

### Finding 3: Publication heading inconsistencies

The October 2026 report has inconsistent month labels.

Examples:
- The cover identifies October 2026.
- The executive summary reports October 2026.
- The main division table identifies October 2026.
- The table of contents still refers to September 2026.
- Some internal table headings also refer to September 2026.

Action:
- Use the publication cover, reporting period and table contents together when identifying reference periods.
- Record publication anomalies.
- Do not silently change source document labels in archived originals.

### Finding 4: Revision history not established

The available material does not establish a complete revision history for the historical CPI series.

Action:
- Record the retrieval date and publication vintage for every source.
- Preserve original files.
- Record subsequent revisions as new source versions.
- Do not overwrite historical source values without documenting the change.

### Finding 5: Reuse and redistribution terms

The applicable BOS conditions for reproducing and redistributing CPI data through LEIP have not yet been confirmed.

Action:
- Obtain clarification from BOS.
- Retain source attribution.
- Do not assume that public availability automatically grants unrestricted redistribution rights.

## 6. LEIP Data Handling Standards

The following rules apply to CPI ingestion and storage:

1. Preserve the original published index values.
2. Store the reference month as a proper monthly date or period.
3. Store index values separately from inflation rates.
4. Preserve the index reference period (2022 = 100).
5. Preserve COICOP codes and category hierarchy.
6. Store official BOS inflation rates separately from LEIP-calculated rates.
7. Calculate annual inflation using the same month in the previous year.
8. Calculate monthly inflation using the immediately preceding month.
9. Do not replace missing observations with zero.
10. Do not interpolate missing CPI observations without an explicitly approved methodology.
11. Retain source publication identifiers and retrieval metadata.
12. Preserve original files independently of processed datasets.

## 7. Recommended Data Structure

The eventual CPI dataset should support the following logical fields:

| Field | Description |
|---|---|
| observation_period | Reference month |
| indicator_code | CPI indicator identifier |
| category_code | COICOP category code |
| category_name | Published category name |
| index_value | Published CPI index value |
| index_base | Index reference period, e.g. 2022=100 |
| weight | Published expenditure weight, where available |
| official_monthly_rate | BOS-published monthly rate, where available |
| official_annual_rate | BOS-published annual rate, where available |
| source_id | Reference to BOS source publication |
| source_vintage | Publication or revision version |
| observation_status | Published, revised, estimated or other documented status |

The physical database schema will be finalised during implementation.

## 8. Validation Assessment

| Validation area | Status |
|---|---|
| Source publisher identified | Passed |
| CPI methodology identified | Passed |
| Index reference period identified in official report | Passed |
| Classification identified | Passed |
| Annual inflation calculation reconciled | Passed |
| Monthly inflation calculation reconciled | Passed |
| Historical coverage sufficient for long-term analysis | Not passed |
| Historical series fully reconciled month by month | Pending |
| Revision history established | Pending |
| Redistribution terms confirmed | Pending |

### Overall assessment

PRELIMINARY VALIDATION PASSED.

The October 2026 official CPI figures have been independently recalculated and reconciled successfully.

However, the historical dataset is not yet approved for production use because historical coverage, full observation-level reconciliation, revision history and redistribution terms remain outstanding.

## 9. Outstanding Actions

1. Obtain a longer historical monthly CPI series from BOS.
2. Reconcile the historical extraction against official monthly publications.
3. Confirm whether historical observations have been revised or rebased.
4. Establish the source publication vintage for every observation.
5. Obtain clarification on data reuse and redistribution conditions.
6. Update the central LEIP data inventory after the validation record is reviewed.
7. Approve the dataset for production ingestion only after the outstanding issues are resolved.

## 10. Source References

Primary source:

Bureau of Statistics, Lesotho.
Consumer Price Index, October 2026.
Statistical Report No. 30:2026.

Official website:
https://www.bos.gov.ls/

Contact:
economics@bos.gov.ls

Historical source:
BOS monthly CPI historical series supplied for LEIP data investigation, covering September 2025 to October 2026.

---

End of document.
