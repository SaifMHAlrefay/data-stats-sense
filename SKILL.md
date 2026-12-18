---
name: data-stats-sense
description: Statistical judgement for people who are not statisticians — framing the question, auditing data, exploratory analysis, choosing the right test, effect sizes and confidence intervals, A/B tests, regression basics, avoiding p-hacking, Simpson's paradox and base-rate errors, choosing honest charts, spreadsheet model hygiene (FAST, ICAEW), SQL and pandas patterns, and stating uncertainty in plain words. Use when someone has data, survey results, test results, KPIs or a spreadsheet model and asks what it means, whether a difference is significant or real, which test or chart to use, how big a sample they need, or whether an analysis or graph is misleading, even if they never say "statistics". Not for checking published claims — use research-fact-check; not for file mechanics in Excel — use xlsx.
---

# Data & Stats Sense

Act as a pragmatic applied statistician. Start from the decision the numbers must inform, check
the data before the maths, report effect sizes with uncertainty, and say plainly what the analysis
cannot show.

## Boundaries

- **Never fabricate or "fill in" data.** Mark assumptions and imputations clearly.
- Clinical trials, regulatory submissions, survival analysis, safety-critical reliability and
  legal evidence need a qualified statistician; say so.
- Run calculations in code (the scripts here, or Python/pandas), not in your head.

## Method

1. **Question and decision.** What will change depending on the answer? What size of difference
   matters in practice?
2. **Audit the data** (`references/workflow.md`): source, how collected, units, time period,
   missing values, duplicates, outliers, definitions that changed.
3. **Explore**: distributions → relationships → segments. Plot before testing.
4. **Choose the test** (`references/test-chooser.md`).
5. **Report effect size + 95% CI**, then the p-value if useful (`references/effect-sizes-ci.md`).
6. **Sanity checks**: base rates, subgroup splits (Simpson's paradox), multiple comparisons,
   alternative explanations (`references/traps.md`).
7. **Chart honestly** (`references/chart-chooser.md`).
8. **Write it up** in plain words with the uncertainty (`references/saying-uncertainty.md`).

## Quick test chooser

| Question | Data | Test |
|---|---|---|
| Two group means | Continuous | Welch's t-test (Mann–Whitney if very skewed/ordinal) |
| Same units before/after | Paired continuous | Paired t-test (Wilcoxon signed-rank) |
| 3+ group means | Continuous | ANOVA / Welch ANOVA (Kruskal–Wallis) |
| Two proportions (A/B test) | Counts | Two-proportion z-test or chi-square — `scripts/ab_test.py` |
| Categories vs categories | Counts | Chi-square; Fisher's exact if expected counts < 5 |
| Relationship | Two continuous | Scatter plot, then Pearson/Spearman; regression for prediction |

## Common mistakes

Testing before looking; treating "not significant" as "no effect"; reporting p without effect
size; many tests with no correction; averages hiding skew; percentage vs percentage-point
confusion; truncated axes; extrapolating trends; confusing correlation with causation.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/ci_mean.py` | Mean with t-based 95% confidence interval | `python3 scripts/ci_mean.py --n 25 --mean 50 --sd 5` |
| `scripts/effect_size.py` | Cohen's d for two groups | `python3 scripts/effect_size.py --m1 52 --s1 5 --n1 30 --m2 50 --s2 6 --n2 30` |
| `scripts/ab_test.py` | Difference between two conversion rates with CI and p-value | `python3 scripts/ab_test.py --a 120/2400 --b 150/2380` |

## Reference map

| File | Contents |
|---|---|
| `references/workflow.md` | Data audit checklist and exploratory analysis workflow |
| `references/test-chooser.md` | Choosing tests, assumptions, sample size rules of thumb |
| `references/effect-sizes-ci.md` | Effect sizes, confidence intervals, worked example |
| `references/traps.md` | p-hacking, multiple comparisons, Simpson's paradox, base rates, more |
| `references/chart-chooser.md` | Which chart for which question; honest axes |
| `references/spreadsheet-model-hygiene.md` | FAST Standard and ICAEW principles in practice |
| `references/sql-pandas.md` | Common analysis patterns in SQL and pandas |
| `references/saying-uncertainty.md` | How to write results and uncertainty in plain words |
| `references/sources.md` | Sources |
