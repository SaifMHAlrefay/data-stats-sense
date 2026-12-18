# Statistical traps

- **p-hacking / garden of forking paths**: trying many analyses and reporting the one that worked.
  Pre-register the main analysis; report everything tried.
- **Multiple comparisons**: with 20 tests at α = 0.05, one false positive is expected. Use the
  Bonferroni correction (α / number of tests) or the less conservative Holm method.
- **Simpson's paradox**: a trend in every subgroup can reverse when groups are combined, because
  group sizes differ. Always check key segments.
- **Base-rate neglect**: rare events produce mostly false alarms even with accurate tests.
- **Regression to the mean**: extreme first measurements tend to be followed by less extreme ones;
  "improvement" after an intervention on the worst performers may be this alone.
- **Survivorship bias**: analysing only what survived (successful firms, returned surveys).
- **Confounding**: a third variable drives both; control for it or use an experiment.
- **Ecological fallacy**: group-level patterns don't necessarily apply to individuals.
- **Peeking in A/B tests**: stopping as soon as p < 0.05 inflates false positives.
- **Absence of evidence ≠ evidence of absence**: a non-significant result from a small study is
  inconclusive.
- **Averages of ratios vs ratios of averages** give different answers; be explicit.
