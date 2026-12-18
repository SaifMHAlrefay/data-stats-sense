# Effect sizes and confidence intervals

## Why
A p-value says how surprising the data would be if there were no effect; it says nothing about
how big or important the effect is. Always report the effect size and its confidence interval.

## Confidence interval for a mean
CI = mean ± t × SE, where SE = s / √n and t comes from the t-distribution with n − 1 degrees of
freedom (≈ 1.96 for large n).

Worked example (`scripts/ci_mean.py --n 25 --mean 50 --sd 5`): n = 25, mean = 50 mm, s = 5 mm →
SE = 1.0 mm; t(24) = 2.064 → **95% CI = 47.94 to 52.06 mm**. The normal approximation (1.96) gives
48.04–51.96, slightly too narrow for small samples.

## Effect sizes
- **Difference in means** in original units (most interpretable).
- **Cohen's d** = (m1 − m2) / pooled SD. Rough guide: 0.2 small, 0.5 medium, 0.8 large (context
  matters more than these labels).
- **Difference in proportions** (percentage points) and **relative risk**.
- **Correlation r**: r² is the share of variance explained.

## Interpreting a CI
"We are 95% confident the true difference lies between X and Y" is the usual plain-language
reading. If the whole interval is too small to matter in practice, the effect is unimportant even
if significant; if it is wide, the study can't tell.
