# Data & Stats Sense

**Statistical judgement for non-statisticians: right test, effect sizes with confidence intervals, A/B tests, honest charts and clean spreadsheet models.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Data). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

## What's inside

```
data-stats-sense/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/chart-chooser.md` | Choosing charts |
| `references/effect-sizes-ci.md` | Effect sizes and confidence intervals |
| `references/saying-uncertainty.md` | Writing results in plain words |
| `references/sources.md` | Sources |
| `references/spreadsheet-model-hygiene.md` | Spreadsheet model hygiene |
| `references/sql-pandas.md` | Common patterns |
| `references/test-chooser.md` | Choosing a test |
| `references/traps.md` | Statistical traps |
| `references/workflow.md` | Data audit and exploratory workflow |

| Script | What it does |
|---|---|
| `scripts/ab_test.py` | Compare two conversion rates: difference with confidence interval and two-sided p-value. |
| `scripts/ci_mean.py` | Mean with a t-based 95% (or other) confidence interval from n, mean and standard deviation. |
| `scripts/effect_size.py` | Cohen's d (pooled SD) and Hedges' g for two independent groups. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/data-stats-sense ~/.claude/skills/data-stats-sense
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/data-stats-sense .claude/skills/data-stats-sense
```

**Claude.ai / Claude desktop app**: download [`dist/data-stats-sense.skill`](dist/data-stats-sense.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Is the difference between these two groups significant?

> Which chart should I use for this data?

> Check my A/B test: 120/2,400 vs 150/2,380.

> Review my spreadsheet model for errors.

> Write a pandas script to summarise sales by month.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
