# LEIP Data Standards

**Version:** 1.0

## 1. Core concepts

- **Indicator:** The measure being reported, such as annual GDP growth.
- **Observation:** A value for an indicator during a defined reference period.
- **Reference period:** The time the observation describes (not the date the file was downloaded).
- **Source:** The organisation or publication from which the information originates.
- **Dataset release:** A specific downloaded or published version of a dataset.

## 2. Required metadata where available

Each imported series should capture:
- Indicator code and name.
- Definition.
- Unit.
- Frequency.
- Geographic coverage.
- Reference period.
- Source organisation.
- Dataset or publication title.
- Original source location.
- Publication date.
- Retrieval date.
- Status (actual, estimate, provisional, revised, or unknown).
- Methodology and caveats.

Unknown metadata must be marked unknown rather than guessed.

## 3. Period conventions

Use unambiguous period values and retain the source's original period representation. Examples include:
- Annual: `2024`
- Quarterly: `2024-Q1`
- Monthly: `2024-01`

Do not compare annual, quarterly, and monthly series as if they were the same frequency.

## 4. Numeric and missing values

- Preserve source precision unless a documented transformation is required.
- Store missing values as missing/null, never as zero.
- Record suppression or unavailable-value markers where relevant.
- Document unit conversions and calculations.
- Do not mix currencies, base years, or index definitions without explicit conversion and explanation.

## 5. Derived indicators

Derived values must include a documented formula, input series, transformation date/version, and caveats. The interface must distinguish derived calculations from values published directly by a source.
