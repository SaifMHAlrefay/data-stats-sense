# Data audit and exploratory workflow

## Audit checklist
- Where did the data come from? How was it collected (survey, sensor, system log, manual entry)?
- What does one row represent? Is the grain consistent?
- Units and currencies consistent? Time zones?
- Time period covered; any gaps; any definition changes mid-series?
- Missing values: how many, where, and why (random or systematic)?
- Duplicates; impossible values (negative ages, dates in the future); outliers (real or errors?).
- Who is missing from the data (survivorship, non-response)?

## Exploratory analysis
1. Summary statistics per column: count, missing, mean, median, min, max, quartiles.
2. Distributions: histograms or box plots. Note skew and outliers.
3. Relationships: scatter plots; cross-tabs for categories.
4. Segments: split by the obvious groups (region, product, time). Do patterns hold?
5. Time: plot over time before comparing periods.
6. Write down hypotheses before formal testing.

## Cleaning rules
Keep the raw data untouched; clean in a script or a separate sheet; log every change; never
delete outliers silently — explain the rule.
