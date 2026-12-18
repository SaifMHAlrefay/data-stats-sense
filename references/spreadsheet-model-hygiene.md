# Spreadsheet model hygiene

## FAST Standard
Financial models should be **Flexible, Appropriate, Structured and Transparent** (FAST Standard,
version 02c, 2019). Key practices:
- Separate inputs, calculations and outputs (ideally separate sheets).
- One consistent formula across each row (time series run left to right).
- No hard-coded numbers inside formulas; every assumption in a labelled input cell.
- Short, readable formulas; split long ones into steps.
- Consistent sign convention and units; label every row with its unit.
- Detail appropriate to the decision — don't over-model the guesswork.

## ICAEW Twenty Principles (4th edition, 2024)
Grouped into: the spreadsheet's business environment; designing and building; risks and controls.
Highlights: decide whether a spreadsheet is the right tool; use a consistent methodology; document
purpose and assumptions; build in checks and alerts from the start; protect parts that shouldn't
change; review and test before relying on results; version control.

## Checks to add to any model
- Balance checks (assets = liabilities + equity; totals equal sum of parts).
- Error trap cell summarising all checks (shows TRUE/FALSE on the output sheet).
- Sensitivity table for the 2–3 most uncertain inputs.
