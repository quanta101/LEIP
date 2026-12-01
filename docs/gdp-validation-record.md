# LEIP GDP Data Validation Record

**Document ID:** LEIP-DQ-GDP-001  
**Project:** Lesotho Economic Intelligence Platform (LEIP)  
**Phase:** Phase 1 — Data Source Investigation  
**Status:** Preliminary validation — not approved for production ingestion  
**Record date:** 2026-12-01  
**Version:** 1.0

---

## 1. Purpose

This document records the preliminary validation of two Bureau of
Statistics (BOS) publications containing annual GDP data for Lesotho.

The objective is to establish whether their annual GDP totals agree,
identify differences in industry classifications and units, and document
issues that must be resolved before production ingestion.

This is a data-quality record, not an official statistical publication.

## 2. Sources examined

### Source A — Annual GDP by Economic Activity

- Publisher: Bureau of Statistics, Lesotho (BOS).
- Table supplied: GDP by Economic Activity, Constant Prices.
- Coverage: 2007–2024.
- Frequency: Annual.
- Industry detail: Detailed economic activities and subcategories.
- Original unit label: `M'000`.
- Acquisition: Table transcribed and supplied during the LEIP investigation.
- Original workbook: Not obtained; the BOS download returned HTTP 404.

The exact publication title, publication date, workbook version and
metadata should be confirmed when the original source becomes available.

### Source B — Quarterly National Accounts, First Quarter 2026

- Publisher: Bureau of Statistics, Lesotho (BOS).
- Publication: Quarterly National Accounts of Lesotho, First Quarter 2026.
- Relevant tables:
  - Table 3A: GDP at Constant Prices, Million Maloti.
  - Table 3B: GDP at Constant Prices, Million Maloti.
- Annual coverage used for comparison: 2007–2024.
- Frequency of underlying dataset: Quarterly, with annual observations.
- Price basis: Constant prices, 2012 base year, as described in the report.
- Unit label: Million Maloti.

The report indicates that estimates can be revised as additional source
information becomes available.

## 3. Annual GDP total comparison

The following comparison uses the GDP totals supplied in Source A and
the annual GDP column in Table 3B of Source B.

Difference is calculated as:

`Source B value - Source A value`

| Year | Source A | Source B | Difference |
|---:|---:|---:|---:|
| 2007 | 16,674 | 16,676 | +2 |
| 2008 | 17,595 | 17,597 | +2 |
| 2009 | 17,375 | 17,376 | +1 |
| 2010 | 18,290 | 18,291 | +1 |
| 2011 | 19,135 | 19,135 | 0 |
| 2012 | 20,347 | 20,347 | 0 |
| 2013 | 20,712 | 20,712 | 0 |
| 2014 | 21,066 | 21,066 | 0 |
| 2015 | 21,724 | 21,725 | +1 |
| 2016 | 22,508 | 22,508 | 0 |
| 2017 | 21,802 | 21,802 | 0 |
| 2018 | 21,479 | 21,479 | 0 |
| 2019 | 21,174 | 21,174 | 0 |
| 2020 | 19,447 | 19,447 | 0 |
| 2021 | 19,890 | 19,888 | -2 |
| 2022 | 20,367 | 20,363 | -4 |
| 2023 | 20,708 | 20,708 | 0 |
| 2024 | 21,789 | 21,789 | 0 |

### Comparison summary

- Years compared: 18.
- Exact numerical matches: 11.
- Non-zero numerical differences: 7.
- Largest absolute difference: 4.
- 2024 numerical values match exactly.

The figures show strong numerical agreement.

However, numerical agreement alone does not establish that the
observations use the same measurement scale, methodology or publication
vintage.

## 4. Critical issue: unit discrepancy

Source A labels its figures `M'000`.

Source B labels its figures `Million Maloti`.

These labels imply different measurement scales if interpreted literally.

The fact that the numerical values are almost identical creates a
material metadata inconsistency that must be resolved.

### Required action

Obtain written clarification from BOS confirming:

1. What `M'000` means in Source A.
2. Whether Source A values are expressed in thousands of Maloti,
   millions of Maloti, or another scale.
3. Whether the values in Source A and Source B are intended to be
   directly comparable.
4. Whether both tables use the same constant-price reference year.

### Data handling decision

Until BOS clarifies the units:

- Preserve the original values exactly as published or supplied.
- Preserve each source's original unit label.
- Do not combine the two series into one production series.
- Do not silently multiply or divide either series by 1,000.
- Do not label Source A values as millions of Maloti without confirmation.

**Status: UNRESOLVED — BLOCKS PRODUCTION INGESTION.**

## 5. Industry classification differences

The publications use different levels of industry aggregation.

Examples:

| Annual table classification | Quarterly report classification |
|---|---|
| Agriculture, forestry and fishing | Agriculture, forestry and fishing |
| Growing of crops | Included in agriculture |
| Farming of animals | Included in agriculture |
| Manufacturing | Manufacturing |
| Food products and beverages | Included in manufacturing |
| Textiles, clothing, footwear and leather | Included in manufacturing |
| Professional, scientific and technical activities | Business services grouping |
| Administrative and support service activities | Business services grouping |
| Education | Education and health grouping |
| Human health and social work activities | Education and health grouping |

This is a provisional conceptual mapping. Exact equivalence must be
checked against the full source tables and BOS classification notes.

### Data handling decision

LEIP must preserve the source-specific industry labels and codes.

A separate classification mapping layer should be maintained if
cross-publication comparisons are required.

Parent industry totals must never be added to their own subcategories.

**Status: MAPPING REQUIRED.**

## 6. Other validation issues

### 6.1 Publication revisions

The quarterly report indicates that estimates may be revised when new
source information becomes available.

LEIP should therefore record:

- Source publication.
- Publication or release date, where available.
- Reference period.
- Retrieval date.
- Dataset version or vintage, where available.
- Revision status, where available.

Older values must not be silently overwritten by newer publication
vintages.

**Status: REVISION TRACKING REQUIRED.**

### 6.2 GDP growth-rate inconsistency

The Q1 2026 report contains an inconsistency between its headline
growth figure of 3.6% and a narrative figure of 2.82%.

This discrepancy has not been resolved.

The relevant reference period, calculation and official figure must be
confirmed against the original report tables or directly with BOS.

LEIP must not select one value silently.

**Status: UNRESOLVED — EXCLUDE THE DISPUTED FIGURE FROM PRODUCTION.**

### 6.3 Annual and quarterly reconciliation

The annual GDP values should be compared with the sum of the
corresponding quarterly observations where the statistical methodology
permits this comparison.

This test has not yet been completed.

Do not assume annual observations are necessarily the arithmetic sum
of quarterly observations without checking BOS methodology.

**Status: PENDING.**

## 7. Validation results

| Validation test | Result |
|---|---|
| Historical annual coverage | Confirmed: 2007–2024 |
| Numerical GDP total comparison | Strong agreement |
| 2024 numerical comparison | Exact match |
| Unit consistency | Unresolved |
| Constant-price reference consistency | Requires confirmation |
| Industry classification mapping | Required |
| Publication revision tracking | Required |
| Q1 2026 growth inconsistency | Unresolved |
| Quarterly-to-annual reconciliation | Pending |

## 8. Production ingestion decision

**Decision: NOT YET APPROVED FOR PRODUCTION INGESTION.**

The two sources are valuable and show strong numerical agreement,
but the unit discrepancy is a blocking issue.

The annual table may be retained as a source artifact for investigation.
It must not yet be treated as a fully validated production dataset.

The quarterly report may also be retained for investigation, with its
publication vintage and metadata preserved.

## 9. Actions required

| Priority | Action | Status |
|---|---|---|
| Critical | Confirm the meaning of `M'000` with BOS | Open |
| Critical | Confirm comparable measurement scales | Open |
| High | Confirm constant-price reference consistency | Open |
| High | Investigate the seven numerical differences | Open |
| High | Resolve Q1 2026 growth-rate inconsistency | Open |
| Medium | Complete industry classification mapping | Open |
| Medium | Test quarterly-to-annual reconciliation | Open |
| Medium | Record publication vintage and revision metadata | Open |

## 10. Source references

1. Bureau of Statistics, Lesotho — Annual GDP by Economic Activity,
   Constant Prices, 2007–2024. Table supplied during LEIP investigation.
2. Bureau of Statistics, Lesotho — Quarterly National Accounts of
   Lesotho, First Quarter 2026. Tables 3A and 3B.
3. Bureau of Statistics, Lesotho — CPI and other statistical publications
   are documented separately in the LEIP source inventory.

The original annual workbook was not available at the time of this
validation record. The supplied table should be checked against the
original publication if it becomes accessible.

---

**LEIP data integrity principle:** No observation should enter the
production dataset until its source, reference period, unit, price basis
and relevant methodological qualifications are documented.
