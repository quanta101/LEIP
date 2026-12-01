# LEIP Foreign Trade Data Validation Record

**Document ID:** LEIP-DQ-TRADE-001  
**Date:** 2026-12-01  
**Version:** 1.0  
**Status:** Preliminary validation — not production-approved

---

## 1. Purpose

This document records the investigation and preliminary validation of Lesotho's foreign trade statistics for LEIP.

It identifies the source, reporting methodology, available indicators, data limitations, internal inconsistencies and outstanding validation requirements.

No figures in this document should be treated as independently verified against the original source files.

## 2. Source Information

| Field | Description |
|---|---|
| Publisher | Bureau of Statistics (BOS), Lesotho |
| Publication | 2nd Quarter Foreign Trade Statistics Report 2026 |
| Report number | Statistical Report No. 23 of 2026 |
| Reference period | April–June 2026 |
| Frequency | Monthly and quarterly |
| Publication target | 60 days after reference period |
| Trade system | General Trade System |
| Classification | SITC Revision 4; HS 2022 at 8-digit level |
| Import valuation | CIF |
| Export valuation | FOB |
| Reporting currency | Maloti |
| Reporting unit | Million Maloti |
| Current source format | Complete report text pasted by the project owner |
| Original PDF/Excel | Not attached; content supplied as pasted text |

## 3. Data Collection and Processing

The report identifies the following principal data sources:

- Revenue Services Lesotho (RSL) administrative records.
- ASYCUDA customs records.
- Lesotho Highlands Development Authority (LHDA) for electricity exports.
- Lesotho Electricity Company (LEC) for electricity imports.

The report describes processing through EUROTRACE and SQL Server, with customs data uploaded from ASYCUDA and converted into Excel tables.

The report notes that administrative data may not capture every commodity flow and may not always fully conform to international merchandise trade statistics recommendations and classifications.

## 4. Headline Quarterly Indicators

All values are in Million Maloti.

| Indicator | Q2 2026 |
|---|---:|
| Imports (CIF) | 8,052.6 |
| Exports (FOB) | 3,900.3 |
| Trade balance (exports minus imports) | -4,152.3 |
| Total trade value (imports plus exports) | 11,952.9 |

Trade balance is calculated as:

Exports - Imports = 3,900.3 - 8,052.6 = -4,152.3

Total trade value is calculated as:

Exports + Imports = 3,900.3 + 8,052.6 = 11,952.9

These calculations reconcile with the headline figures supplied in the report.

## 5. Monthly Trade Data

All values are in Million Maloti.

| Month | Exports | Imports | Trade balance | Total trade value |
|---|---:|---:|---:|---:|
| April 2026 | 1,297.0 | 2,684.1 | -1,387.1 | 3,981.1 |
| May 2026 | 1,335.6 | 2,712.3 | -1,376.7 | 4,047.9 |
| June 2026 | 1,267.7 | 2,656.2 | -1,388.5 | 3,923.9 |
| Q2 2026 | 3,900.3 | 8,052.6 | -4,152.3 | 11,952.9 |

### Reconciliation checks

- Monthly exports sum to the reported quarterly exports.
- Monthly imports sum to the reported quarterly imports.
- Monthly trade balances sum to the reported quarterly trade balance.
- Monthly total trade values sum to the reported quarterly total trade value.

**Result:** Headline monthly and quarterly arithmetic reconciles.

## 6. Available Data Dimensions

The report provides several potential datasets for LEIP:

### 6.1 Monthly trade indicators
- Imports.
- Exports.
- Trade balance.
- Total trade value.

### 6.2 Commodity classification
- Imports by SITC section.
- Exports by SITC section.
- Commodity-level detail in the annexes where available.
- HS 2022 classification at 8-digit level.

### 6.3 Trading partner information
- Imports by partner country.
- Exports by partner country.
- Partner-country shares of total trade.
- Partner and commodity breakdowns in annex tables.

### 6.4 Major commodity groupings
The report also discusses major commodity groups, including food and beverages, mineral fuels, clothing and footwear, bulk water and diamonds.

These groupings must be mapped carefully to the underlying classifications before being combined with SITC or HS datasets.

## 7. Preliminary Data Quality Findings

### 7.1 Partner-country totals

The top ten import partners account for approximately M7,821.2 million, or 97.1% of reported imports.

The top ten export partners account for approximately M3,893 million, or 99.8% of reported exports.

These are top-ten subtotals, not complete world totals. They must not replace the headline totals.

### 7.2 SACU import discrepancy

The report narrative gives SACU imports as M6,616.3 million.

Annex I reports approximately M6,646 million.

The discrepancy requires clarification from BOS. Neither figure should be silently selected as the definitive value.

### 7.3 Manufactured exports

Exports classified as manufactured goods chiefly by material show the following monthly values:

| Month | Value (Million Maloti) |
|---|---:|
| April 2026 | 351.4 |
| May 2026 | 268.1 |
| June 2026 | 91.2 |

The decline is substantial. It should be investigated against the underlying commodity data and possible classification or reporting changes before drawing economic conclusions.

### 7.4 Classification consistency

The report uses both SITC Revision 4 and HS 2022.

These are different classification systems. LEIP must retain the original classification and version for each observation.

A mapping between the two systems must not be assumed to be one-to-one.

### 7.5 CIF and FOB valuation

Imports are valued CIF, while exports are valued FOB.

The resulting merchandise trade balance is the measure reported by BOS. It should not be presented as the balance of payments current account or assumed to be directly equivalent to national-accounts net exports.

### 7.6 Data coverage limitations

The report acknowledges that customs administrative records may not capture all commodity flows and may not fully align with international recommendations.

This limitation must be visible in LEIP's source metadata and documentation.

### 7.7 Source transcription

The report contents were supplied as pasted text from the original publication because file attachment was unavailable.

The figures and methodology are treated as source-reported information, but the transcription has not been independently checked against the original PDF or Excel workbook.

## 8. Preliminary LEIP Indicator Recommendations

The following indicators are suitable candidates for the initial trade dataset:

| Indicator | Frequency | Initial priority |
|---|---|---|
| Merchandise imports | Monthly | High |
| Merchandise exports | Monthly | High |
| Merchandise trade balance | Monthly | High |
| Total merchandise trade value | Monthly | Medium |
| Imports by commodity group | Monthly | High |
| Exports by commodity group | Monthly | High |
| Imports by partner country | Quarterly | Medium |
| Exports by partner country | Quarterly | Medium |

The first three indicators provide a useful foundation for a trade dashboard.

Commodity and partner breakdowns can be introduced after their tables and classifications have been validated.

## 9. Production Approval Requirements

Before this dataset is approved for production ingestion:

1. Resolve the SACU import discrepancy with BOS.
2. Investigate the sharp decline in manufactured goods chiefly by material.
3. Verify the relationship between the major commodity groupings and SITC/HS classifications.
4. Preserve CIF and FOB valuation distinctions.
5. Confirm whether historical quarterly and monthly datasets are available in consistent formats.
6. Record publication vintage and revisions for every imported dataset.
7. Preserve original source values and document all transformations.
8. Establish the applicable BOS data-use and redistribution permissions.

## 10. Validation Summary

| Validation area | Preliminary result |
|---|---|
| Publisher identified | Pass |
| Reporting period identified | Pass |
| Units and valuation identified | Pass |
| Collection methodology documented | Pass |
| Monthly-to-quarterly arithmetic | Pass |
| Partner coverage understood | Pass |
| SACU figures reconciled | Pending |
| Manufactured exports investigated | Pending |
| Classification mapping verified | Pending |
| Historical series validated | Pending |
| Original publication independently checked | Pending |
| Redistribution permissions confirmed | Pending |

**Overall status: Preliminary validation only. Not approved for production ingestion.**

## 11. Source Reference

Bureau of Statistics, Lesotho. Statistical Report No. 23 of 2026: 2nd Quarter Foreign Trade Statistics Report 2026.

Reference period: April–June 2026.

Source content supplied to the LEIP project through a text transcription of the publication.

---

**LEIP — Lesotho Economic Intelligence Platform**  
Understand the numbers, explore the trends, and trace the sources.
