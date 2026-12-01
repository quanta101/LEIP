# LEIP Data Inventory

**Document ID:** LEIP-DATA-INV-001  
**Date:** 2026-12-01  
**Version:** 1.0  
**Status:** Initial inventory — under investigation

---

## 1. Purpose

This document is the central inventory of economic datasets identified for the Lesotho Economic Intelligence Platform (LEIP).

It records:
- Dataset identity and subject.
- Publishing institution and source publication.
- Historical coverage and frequency.
- Units, classifications and methodology.
- Current availability and validation status.
- Known limitations and outstanding questions.
- Potential use within LEIP.

This inventory is a living document. It must be updated whenever new datasets are discovered, validated, corrected or approved for implementation.

## 2. Dataset Status Definitions

| Status | Meaning |
|---|---|
| Identified | A relevant dataset or publication has been located. |
| Acquired | Dataset content has been obtained by LEIP. |
| Preliminary validation | Initial checks have been performed, but unresolved issues remain. |
| Validated | Required quality and consistency checks have been completed. |
| Production approved | Source, methodology, licensing and quality requirements have been addressed. |
| Rejected | Dataset is unsuitable for the intended purpose. |

A dataset must not be treated as production approved merely because its figures are available.

## 3. Dataset Register

| Dataset ID | Subject | Publisher | Coverage | Frequency | Current status |
|---|---|---|---|---|---|
| LEIP-GDP-ANNUAL-001 | GDP by economic activity | BOS | 2007–2024 | Annual | Preliminary validation |
| LEIP-GDP-QUARTERLY-001 | Quarterly national accounts | BOS | 2007–2026 Q1 | Quarterly | Preliminary validation |
| LEIP-CPI-HIST-001 | Consumer Price Index historical series | BOS | Sep 2025–Oct 2026 | Monthly | Acquired; preliminary |
| LEIP-CPI-REPORT-001 | October 2026 CPI report | BOS | October 2026 | Monthly publication | Acquired; preliminary |
| LEIP-TRADE-QUARTERLY-001 | Foreign trade statistics | BOS | 2026 Q2 | Quarterly report with monthly data | Preliminary validation |
| LEIP-TRADE-ANNUAL-001 | Annual foreign trade statistics | BOS | 2021–2025 | Annual | Preliminary validation |

**Important:** The coverage shown is the coverage identified in the material currently available to the project. It does not establish that the publisher has no earlier or more recent data.

---

## 4. Dataset Records

### 4.1 Annual GDP by Economic Activity

**Dataset ID:** LEIP-GDP-ANNUAL-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Source | Annual National Accounts 2024 publication tables |
| Subject | GDP by economic activity |
| Coverage | 2007–2024 |
| Frequency | Annual |
| Unit as published | M'000 |
| Price basis | Constant prices; base year requires confirmation |
| Available format | Table supplied as pasted text |
| Original Excel workbook | BOS catalogue link encountered a 404 error |

**Available content:**
- GDP by economic activity.
- Detailed industry breakdowns.
- Gross domestic product totals.
- Historical annual observations.

**Key observations:**
- The annual GDP table contains more detailed industry classifications than the quarterly report.
- Parent industry totals and their component industries must not be added together.
- The unit label M'000 has not been reconciled with the quarterly report's Million Maloti unit.
- The constant-price reference year for this annual table still requires confirmation.

**Outstanding work:**
1. Confirm the meaning and scale of M'000 with BOS.
2. Confirm the annual constant-price base year.
3. Obtain the original workbook if possible.
4. Establish whether the annual figures are final, revised or provisional.
5. Reconcile the annual series with quarterly national accounts.

**Current use:** Historical GDP analysis, subject to resolution of unit and methodology questions.

### 4.2 Quarterly National Accounts

**Dataset ID:** LEIP-GDP-QUARTERLY-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Publication | Quarterly National Accounts of Lesotho, First Quarter 2026 |
| Subject | Quarterly GDP |
| Coverage | Historical tables from 2007 through 2026 Q1 |
| Frequency | Quarterly |
| Unit | Million Maloti |
| Price basis | Constant prices, 2012 base year |
| National accounts framework | 2008 SNA |
| Production approach | GDP by production |
| Available format | Report text supplied to LEIP |

**Available content:**
- GDP at current prices.
- GDP at constant prices.
- GDP by economic activity.
- GDP growth rates and contributions.
- Seasonally adjusted GDP.
- Quarterly and annual observations in the report tables.
- Methodological notes and revision information.

**Key observations:**
- The report uses 15 industry groupings.
- Estimates may be revised as additional source information becomes available.
- The annual totals in Table 3B are numerically close to the annual GDP table supplied separately.
- The two sources must remain separately identifiable until their units, vintages and methodologies are reconciled.
- The report contains an apparent inconsistency between the headline real GDP growth figure of 3.6% and a narrative figure of 2.82%.

**Outstanding work:**
1. Resolve the Q1 2026 growth-rate inconsistency with BOS.
2. Reconcile annual and quarterly GDP series.
3. Confirm the annual GDP unit discrepancy.
4. Document revisions and publication vintages.
5. Confirm how quarterly values should be aggregated or compared with annual values.

**Current use:** Candidate for quarterly GDP analysis after outstanding validation issues are resolved.

### 4.3 CPI Historical Monthly Series

**Dataset ID:** LEIP-CPI-HIST-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Subject | Consumer Price Index |
| Coverage | September 2025–October 2026 |
| Frequency | Monthly |
| Number of periods | 14 |
| Available format | Tab-separated text supplied to LEIP |
| Content | Overall index and expenditure categories |

**Available content:**
- Overall CPI index.
- Food and non-alcoholic beverages.
- Housing and utilities.
- Transport.
- Other expenditure categories.
- Detailed product-level observations, where supplied.

**Key observations:**
- The series contains monthly index observations, not just published inflation rates.
- Index changes calculated by LEIP must be distinguished from officially published inflation rates.
- A calculated year-on-year percentage change must not silently replace the official BOS inflation figure.
- Index reference period and weights should be confirmed against the relevant BOS methodology.

**Outstanding work:**
1. Confirm the index reference period.
2. Confirm expenditure weights and classification.
3. Verify the full monthly series against BOS publications.
4. Check for missing periods and duplicate observations.
5. Establish whether historical observations are revised.

**Current use:** Candidate for CPI trend analysis and inflation visualisations after methodology and series checks.

### 4.4 CPI October 2026 Statistical Report

**Dataset ID:** LEIP-CPI-REPORT-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Publication | CPI Statistical Report No. 30:2026 |
| Reference period | October 2026 |
| Frequency | Monthly |
| Index reference period | 2022 = 100 |
| Classification | COICOP |
| Household coverage | Private households in Lesotho |
| Weights | 2017/2018 Household Budget Survey |
| Available format | Report content supplied to LEIP |

**Official figures reported:**
- Annual inflation: 3.5%.
- Monthly inflation: 0.9%.
- Transport annual price increase: 20.5%.
- Restaurants and hotels annual price increase: 7.2%.
- Clothing and footwear annual price increase: 4.8%.
- Housing annual price increase: 2.0%.

Transport contributed approximately 2.1 percentage points to annual inflation according to the report.

**Key observations:**
- The report's cover identifies October 2026, but some internal table headings and contents still refer to September 2026.
- This is a publication consistency issue that should be documented.
- The official reported inflation figures should be preserved as published.

**Outstanding work:**
1. Investigate the inconsistent internal month references.
2. Confirm the report's tables correspond to October 2026.
3. Compare official inflation figures with calculations from the historical CPI series.
4. Preserve official published values separately from LEIP-derived calculations.

**Current use:** Candidate for the latest CPI headline and category analysis, subject to document consistency checks.

### 4.5 Foreign Trade Statistics

**Dataset ID:** LEIP-TRADE-QUARTERLY-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Publication | Statistical Report No. 23 of 2026 |
| Title | 2nd Quarter Foreign Trade Statistics Report 2026 |
| Reference period | April–June 2026 |
| Frequency | Monthly observations within quarterly publication |
| Trade system | General Trade System |
| Import valuation | CIF |
| Export valuation | FOB |
| Classification | SITC Rev.4 and HS 2022 |
| Unit | Million Maloti |
| Available format | Complete report text pasted into the LEIP conversation |

**Identified data sources:**
- Revenue Services Lesotho administrative records.
- ASYCUDA customs data.
- Lesotho Highlands Development Authority for electricity exports.
- Lesotho Electricity Company for electricity imports.

**Available content:**
- Monthly imports and exports.
- Monthly trade balance.
- Total trade value.
- Imports and exports by SITC section.
- Trading partner breakdowns.
- Commodity and partner annex tables.

**Q2 2026 headline figures:**

| Indicator | Value (Million Maloti) |
|---|---:|
| Imports | 8,052.6 |
| Exports | 3,900.3 |
| Trade balance | -4,152.3 |
| Total trade value | 11,952.9 |

**Key observations:**
- Monthly headline values reconcile with quarterly totals.
- The top-ten partner subtotals are not complete world totals.
- The narrative and annex contain a discrepancy in SACU imports.
- Manufactured goods chiefly by material show a substantial decline between April and June.
- CIF imports and FOB exports must remain distinguishable.
- Merchandise trade balance must not be confused with the balance of payments current account.

**Outstanding work:**
1. Resolve the SACU discrepancy.
2. Investigate the manufactured-goods export movement.
3. Verify commodity grouping and classification mappings.
4. Locate comparable historical trade publications.
5. Establish the availability of consistent monthly data beyond Q2 2026.
6. Confirm BOS data-use and redistribution permissions.

**Current use:** Candidate for a trade dashboard, with Q2 2026 as an initial reference period. Historical trend analysis requires additional periods.


### 4.6 Annual Foreign Trade Statistics

**Dataset ID:** LEIP-TRADE-ANNUAL-001

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Publication | Statistical Report No. 8 of 2026 |
| Title | Annual Foreign Trade Statistics Report 2025 |
| Reference period | 2021–2025 |
| Frequency | Annual |
| Trade system | General Trade System |
| Import valuation | CIF |
| Export valuation | FOB |
| Classification | SITC Rev.4 (provisional; technical note also refers to SITC Rev.3) and HS 2022 |
| Unit | Million Maloti |
| Available format | Complete report text pasted into the LEIP conversation |

**Identified data sources:**
- Revenue Services Lesotho administrative records and ASYCUDA.
- Lesotho Highlands Development Authority for electricity and bulk water exports.
- Lesotho Electricity Company for electricity imports.

**Available content:**
- Annual imports and exports for 2021–2025.
- Imports and exports by SITC category.
- Trading partner breakdowns.
- Partner-by-SITC annex tables.
- Methodological notes and trade coverage information.

**Annual headline figures:**

| Year | Imports (M million) | Exports (M million) | Calculated trade balance (M million) |
|---:|---:|---:|---:|
| 2021 | 26,949 | 13,817 | -13,132 |
| 2022 | 30,362 | 14,624 | -15,738 |
| 2023 | 31,814 | 15,217 | -16,597 |
| 2024 | 33,970 | 18,170 | -15,800 |
| 2025 | 33,501 | 15,815 | -17,686 |

Trade balances above are calculated by LEIP as exports minus imports. They are not transcribed from a numerical balance table in the report.

**Key observations:**
- Imports declined by approximately 1.4% in 2025 compared with 2024.
- Exports declined by approximately 13.0%.
- The calculated merchandise trade deficit widened by M1,886 million, approximately 11.9%.
- The 2025 import SITC category values sum to M33,500 million, M1 million below the published total.
- The 2025 export SITC category values sum to M15,814 million, M1 million below the published total.
- The report's narrative contains apparent errors in the description of import category shares and the direction of recent trade trends.
- The executive summary swaps the USA and Belgium export partner percentages shown in the detailed partner table.
- The report's technical notes refer to SITC Rev.3, while its methodology and annex labels refer to SITC Rev.4.
- The source report acknowledges that customs records may not capture all international commodity flows.

**Outstanding work:**
1. Clarify the SITC revision used for the published observations.
2. Investigate the M1 million differences between category sums and published totals.
3. Resolve the partner percentage inconsistency in the executive summary.
4. Obtain the 2025 quarterly foreign trade reports for annual-to-quarterly reconciliation.
5. Compare the annual observations with the quarterly series without assuming they must match before methodology and coverage are checked.
6. Confirm BOS data-use and redistribution permissions.

**Current use:** Candidate for annual merchandise trade trend analysis. The series remains under preliminary validation and should be kept separate from quarterly trade observations.

---

## 5. Cross-Dataset Considerations

### 5.1 Units

Different publications may express values in:
- Maloti.
- Thousand Maloti.
- Million Maloti.
- Index points.
- Percentages.

LEIP must preserve the original published unit and record any conversion explicitly.

No conversion should be applied until the original unit is understood.

### 5.2 Frequency

The identified datasets have different frequencies:

| Subject | Frequency |
|---|---|
| GDP | Annual and quarterly |
| CPI | Monthly |
| Foreign trade | Monthly observations and quarterly reporting |

Datasets with different frequencies must not be combined as though they describe identical periods.

### 5.3 Classifications

Known classification systems include:
- GDP industry classifications.
- COICOP for CPI.
- SITC Revision 4 for trade.
- HS 2022 for detailed trade commodities.

Classification mappings must be explicit, versioned and documented.

### 5.4 Publication vintages and revisions

LEIP must preserve the publication date and source vintage associated with each dataset.

When BOS revises a historical observation:
- Retain the original source file.
- Record the revised value.
- Record the publication in which the revision appeared.
- Document the transformation or replacement.
- Avoid silently overwriting historical source data.

### 5.5 Missing observations

Missing values must remain missing.

LEIP must never:
- Replace missing observations with zero.
- Silently interpolate missing values.
- Invent historical observations.
- Mix estimates and official observations without labelling them.

---

## 6. Initial Indicator Priorities

The following are proposed priorities for the first public version of LEIP.

| Indicator | Source | Frequency | Priority |
|---|---|---|---|
| Real GDP growth | BOS quarterly/annual national accounts | Quarterly/annual | High |
| GDP by economic activity | BOS national accounts | Quarterly/annual | High |
| CPI index | BOS CPI | Monthly | High |
| Annual inflation | BOS CPI reports | Monthly | High |
| Monthly inflation | BOS CPI reports | Monthly | High |
| Merchandise exports | BOS foreign trade | Monthly | High |
| Merchandise imports | BOS foreign trade | Monthly | High |
| Merchandise trade balance | BOS foreign trade | Monthly | High |
| Trade by commodity | BOS foreign trade | Monthly/quarterly | Medium |
| Trade by partner country | BOS foreign trade | Monthly/quarterly | Medium |

These are candidate indicators, not production-approved indicators.

The final selection depends on data continuity, quality, methodology and permitted use.

---

## 7. Source Institutions

| Institution | Role in LEIP | Priority |
|---|---|---|
| Bureau of Statistics (BOS) | Primary source for national statistics, GDP, CPI and foreign trade | Primary |
| Central Bank of Lesotho (CBL) | Monetary, financial and external-sector statistics | Primary for relevant domains |
| World Bank | Supplementary international development and macroeconomic datasets | Supplementary |

World Bank observations must retain their own source attribution and methodology. They must not be silently substituted for BOS observations.

---

## 8. Data Governance Requirements

Before production ingestion, each dataset must have:

1. A unique dataset identifier.
2. A named publisher and source publication.
3. A recorded retrieval or acquisition date.
4. A documented reference period and frequency.
5. Original units and classifications.
6. A record of known limitations.
7. A reproducible transformation history.
8. A documented validation outcome.
9. An appropriate data-use and redistribution assessment.

Original source material must be preserved separately from processed datasets.

---

## 9. Overall Project Assessment

### Current inventory

| Subject | Identified | Acquired | Preliminary checks | Production approved |
|---|---|---|---|---|
| Annual GDP | Yes | Yes | Yes | No |
| Quarterly GDP | Yes | Yes | Yes | No |
| CPI historical series | Yes | Yes | Partial | No |
| CPI October report | Yes | Yes | Partial | No |
| Foreign trade Q2 2026 | Yes | Yes | Yes | No |
| Foreign trade 2025 annual | Yes | Yes | Yes | No |

### Main gaps

- Historical monthly foreign trade series.
- Reconciliation of 2025 annual foreign trade totals with the four quarterly reports for 2025.
- More complete historical CPI series.
- Verified annual GDP units and base year.
- Reconciled quarterly and annual GDP observations.
- Additional historical and current economic indicators.
- Written clarification of unresolved BOS publication discrepancies.
- Confirmed permissions for public redistribution.

### Current decision

The project has identified a promising initial collection of six official economic dataset records, including annual and quarterly foreign trade publications.

However, none of the six dataset records is currently marked production approved.

The next phase should focus on source completeness, validation, historical coverage and data permissions before application ingestion begins.

---

**LEIP — Lesotho Economic Intelligence Platform**

Understand the numbers, explore the trends, and trace the sources.
