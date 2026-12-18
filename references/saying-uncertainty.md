# Writing results in plain words

Template:
> Variant B converted 6.30% of visitors (150 of 2,380) versus 5.00% for A (120 of 2,400) —
> 1.30 percentage points higher (95% CI −0.01 to +2.61 points, p = 0.051). The data lean towards
> B but are also consistent with no difference; run to the planned sample size before deciding.

(Numbers from `scripts/ab_test.py --a 120/2400 --b 150/2380`.)

Rules:
- Lead with the effect in real units, then the interval, then the p-value if needed.
- Say what the result does not show (causation, other markets, long-term effects).
- Avoid "proves"; use "suggests", "is consistent with", "we can't tell yet".
- Give the sample size and time period.
- Separate the statistical result from the business recommendation.
