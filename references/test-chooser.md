# Choosing a test

| Goal | Outcome type | Groups | Parametric | Non-parametric |
|---|---|---|---|---|
| Compare 2 independent groups | Continuous | 2 | Welch t-test | Mann–Whitney U |
| Compare paired measurements | Continuous | 2 paired | Paired t-test | Wilcoxon signed-rank |
| Compare 3+ groups | Continuous | 3+ | One-way / Welch ANOVA + post-hoc | Kruskal–Wallis + Dunn |
| Compare proportions | Binary | 2 | Two-proportion z / chi-square | Fisher's exact (small counts) |
| Association of categories | Categorical | — | Chi-square test of independence | Fisher's exact |
| Linear relationship | Continuous × continuous | — | Pearson r, linear regression | Spearman rho |
| Predict binary outcome | Binary | — | Logistic regression | — |

## Assumptions to check
- Independence of observations (the big one: repeated measures and clustered data need special
  methods).
- Approximate normality matters less with larger samples (roughly n > 30 per group) for means.
- Welch's t-test does not assume equal variances — use it by default.

## Sample size rules of thumb
- To detect a medium effect (d ≈ 0.5) with 80% power at α = 0.05 in a two-group comparison needs
  about 64 per group; a small effect (d ≈ 0.2) needs about 394 per group.
- For A/B tests on conversion rates, small absolute differences need thousands per arm; decide the
  sample size before starting and don't stop early when a result looks good.
- Use a power calculator (e.g. G*Power, statsmodels) for anything that matters.
