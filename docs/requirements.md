# LEIP Product Requirements

**Version:** 1.0  
**Status:** Initial requirements baseline

## 1. Functional requirements

| ID | Requirement | Priority | Acceptance guidance |
|---|---|---|---|
| FR-01 | Provide an economic overview dashboard | Must | Dashboard presents only indicators with validated source data |
| FR-02 | Display GDP and growth information | Must | Values, units, periods, source, and notes are visible |
| FR-03 | Display inflation/CPI information | Must | Definitions and series are not conflated |
| FR-04 | Display trade information | Must | Imports, exports, and balance are clearly defined |
| FR-05 | Allow historical period exploration | Must | Users can inspect available periods without implying missing periods are zero |
| FR-06 | Explain indicators in plain language | Must | Each indicator has a concise definition and interpretation caveat |
| FR-07 | Show provenance and metadata | Must | Every series identifies source and reference period |
| FR-08 | Export selected data | Should | Download includes units, periods, and source metadata |
| FR-09 | Compare selected periods | Should | Comparison uses compatible definitions and units |
| FR-10 | Compare selected SADC countries | Later | Only comparable series and periods are shown |
| FR-11 | Provide forecasting | Later | Requires a separate validation and uncertainty policy |
| FR-12 | Provide AI-assisted analysis | Later | Outputs must be source-grounded and clearly labelled |

## 2. User requirements

### General public
- Understand key indicators without specialist knowledge.
- See what a statistic means and when it was measured.
- Find the original source.

### Students and researchers
- Explore historical observations.
- Inspect definitions and methodology.
- Download available data with metadata.

### Analysts and institutions
- Compare trends where series are genuinely comparable.
- Identify source publications and data freshness.
- Understand limitations and revisions.

## 3. Non-functional requirements

- Responsive on mobile, tablet, and desktop.
- Accessible chart labels, contrast, and non-colour-only cues.
- Efficient loading and sensible API response sizes.
- Input validation and secure configuration.
- Repeatable data processing and automated tests.
- Maintainable modular code and documented interfaces.
- Clear handling of unavailable, missing, provisional, and revised values.

## 4. First-release exclusions

No user accounts, public submissions, real-time market feeds, automated forecasts, AI-generated conclusions, or promise of complete national statistical coverage.

## 5. Acceptance principles

A feature is not complete merely because it renders. It must use validated data, communicate units and reference periods, identify its source, handle missing values, and have appropriate tests.
