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

---

# Q1 2026 Validation Addendum

**Publication:** 1st Quarter Foreign Trade Statistics Report 2026  
**Report number:** Statistical Report No. 15 of 2026  
**Reference period:** January–March 2026  
**Publisher:** Bureau of Statistics, Lesotho  
**Source:** Complete report text supplied by the project owner  
**Validation status:** Preliminary; unresolved discrepancies remain

## A1. Methodology and Comparability

The Q1 report specifies:

- General Trade System.
- Imports valued CIF.
- Exports valued FOB.
- SITC Revision 4.
- HS 2022 at 8-digit level.
- Revenue Services Lesotho (RSL) administrative records and ASYCUDA.
- Lesotho Highlands Development Authority (LHDA) for electricity and bulk water exports.
- Lesotho Electricity Company (LEC) for electricity imports.
- EUROTRACE and SQL Server processing.
- Target publication lag of 60 days.

These methodological statements are consistent with those documented in the Q2 2026 report. This supports preliminary comparison, but does not independently establish full consistency of all underlying tables and commodity groupings.

## A2. Q1 2026 Headline Figures

All values are in Million Maloti.

| Indicator | Q1 2026 published value |
|---|---:|
| Imports (CIF), Annex I world total | 7,422 |
| Exports (FOB), Annex I world total | 3,640 |
| Trade balance | -3,782 |
| Total trade value | 11,062 |

Monthly figures:

| Month | Imports | Exports | Trade balance |
|---|---:|---:|---:|
| January 2026 | 2,361 | 1,039 | -1,322 |
| February 2026 | 2,481 | 1,489 | -992 |
| March 2026 | 2,581 | 1,113 | -1,468 |
| Monthly sum | 7,423 | 3,641 | -3,782 |

Monthly sums differ from Annex I world totals by M1 million for imports and M1 million for exports.

The monthly trade balances sum to the reported quarterly balance of -M3,782 million.

Total trade value calculated from Annex I is M11,062 million. Monthly sums produce M11,064 million.

These differences may reflect rounding, but this has not been confirmed by BOS.

## A3. Q1 and Q2 2026 Comparison

| Indicator | Q1 2026 | Q2 2026 |
|---|---:|---:|
| Imports | 7,422 | 8,052.6 |
| Exports | 3,640 | 3,900.3 |
| Trade balance | -3,782 | -4,152.3 |
| Total trade value | 11,062 | 11,952.9 |

Q1 uses Annex I world totals; Q2 uses the published quarterly totals.

Calculated quarter-on-quarter changes:

- Imports increased by approximately 8.5%.
- Exports increased by approximately 7.2%.
- The trade deficit widened by approximately 9.8%.
- Total trade value increased by approximately 8.1%.

These are LEIP calculations, not separately published BOS growth indicators.

## A4. Q1 Data Quality Findings

### A4.1 Outdated overview figures

The Q1 publication contains an overview labelled "4th Quarter 2025". It reports imports of M7,423 million and exports of M3,641 million rather than clearly presenting a Q1 2026 overview.

These figures resemble the Q1 monthly sums, but the period label is inconsistent.

Do not treat this overview as a reliable Q1 summary without clarification.

### A4.2 Monthly and quarterly total differences

Monthly imports sum to M7,423 million, while Annex I reports M7,422 million.

Monthly exports sum to M3,641 million, while Annex I reports M3,640 million.

Status: Unresolved; possible rounding difference.

### A4.3 Import partner table arithmetic

The ten import partner values in Table 2 sum to M7,174 million, while the table reports M7,153 million.

The displayed values are:

- South Africa: M6,180 million
- China with Taiwan: M531 million
- Japan: M212 million
- India: M62 million
- Zimbabwe: M53 million
- Germany: M36 million
- Mozambique: M34 million
- Hong Kong: M23 million
- Zambia: M22 million
- USA: M21 million

Annex I separately reports China at M531 million and Taiwan at M71 million. The Table 2 label "China with Taiwan" and its M531 million value require clarification.

Status: Unresolved; do not use the partner table total as a reconciled world total.

### A4.4 SACU and SADC discrepancy

The narrative describes SACU imports as M6,317 million.

Annex I reports:

| Group | Imports (Million Maloti) |
|---|---:|
| SACU | 6,208 |
| SADC | 6,317 |

The narrative appears to attribute the SADC figure to SACU.

Status: Unresolved reporting or labelling error.

### A4.5 Export partner coverage

The ten export partner values in Table 4 sum to M3,632 million. Annex I reports world exports of M3,640 million.

The M8 million difference may represent other partners or rounding. The table reports a total of M3,632 million and 99.8 percent.

The top-ten total must not replace the world total.

### A4.6 Commodity grouping consistency

The Q1 report states clothing and footwear represented 67.2 percent of major export commodities.

The Q2 report identifies clothing and footwear at 36.5 percent and bulk water at 33.7 percent.

These figures may reflect different groupings, source tables or classification treatment. The major commodity groupings must not be assumed to be directly comparable with SITC categories without a documented mapping.

Status: Unresolved; classification investigation required.

### A4.7 Export monthly movements

Q1 SITC figures for manufactured goods classified chiefly by material:

| Month | Value (Million Maloti) |
|---|---:|
| January 2026 | 75 |
| February 2026 | 479 |
| March 2026 | 97 |

The February increase is substantial. Underlying HS commodity records should be examined before interpreting this as a change in industrial production or export performance.

Status: Requires investigation.

## A5. Q1 Data Handling Rules

For LEIP:

1. Preserve Q1 monthly figures exactly as published.
2. Preserve Annex I world totals separately from monthly sums.
3. Do not replace quarterly totals with recalculated monthly sums.
4. Do not silently adjust the import partner total.
5. Preserve separate China and Taiwan Annex I records.
6. Retain SACU and SADC values with their original labels.
7. Keep major commodity groupings separate from SITC classifications until mapped.
8. Store publication number, reference period, units, valuation and classification version.
9. Record future BOS corrections as a new source vintage.
10. Do not infer economic explanations from individual monthly commodity movements without supporting evidence.

## A6. Outstanding Production Approval Requirements

1. Clarify Q1 monthly-versus-quarterly differences.
2. Resolve Q1 import partner table arithmetic.
3. Confirm China and Taiwan partner presentation.
4. Resolve SACU/SADC labelling discrepancy.
5. Investigate Q1 export commodity grouping differences.
6. Investigate the February 2026 manufactured-goods export spike.
7. Resolve the Q2 SACU import discrepancy documented in the existing Q2 findings.
8. Investigate the Q2 manufactured-goods export decline.
9. Verify historical quarterly and annual series consistency.
10. Confirm BOS data-use and redistribution permissions.

## A7. Updated Validation Summary

| Validation area | Status |
|---|---|
| Q1 publication identified | Pass |
| Q1 reporting period identified | Pass |
| Q1 methodology documented | Pass |
| Q1 classification documented | Pass |
| Q1 monthly trade balance arithmetic | Pass |
| Q1 monthly-to-quarterly totals | Pending |
| Q1 import partner arithmetic | Pending |
| Q1 SACU/SADC consistency | Pending |
| Q1 commodity grouping comparability | Pending |
| Q1 and Q2 methodology comparison | Preliminary pass |
| Historical series validation | Pending |
| Original publication independently checked | Pending |
| Redistribution permissions confirmed | Pending |

**Overall status: Preliminary validation only. Q1 and Q2 2026 are not approved for production ingestion.**

## A8. Q1 Source Reference

Bureau of Statistics, Lesotho. Statistical Report No. 15 of 2026: 1st Quarter Foreign Trade Statistics Report 2026.

Reference period: January–March 2026.

Source content supplied to the LEIP project through a complete text transcription of the publication.

---
