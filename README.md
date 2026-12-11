# Cookie Cats A/B Test (guided practice)

Should the mobile game Cookie Cats move its first gate from level 30 to level 40?

**Recommendation: keep the gate at level 30.** Moving it to level 40 lowered day-7 retention by 0.82 percentage points (95% CI: 0.31 to 1.33, p = 0.0016).

This is a guided practice project on a widely used public dataset, not original research.

## Results

| Metric | gate_30 | gate_40 | Difference | 95% CI | Significant? |
|---|---|---|---|---|---|
| **Day-7 retention (primary)** | 19.02% | 18.20% | -0.82 pp | -1.33 to -0.31 | **Yes** (p = 0.0016) |
| Day-1 retention | 44.82% | 44.23% | -0.59 pp | -1.24 to 0.06 | No (p = 0.074) |
| Mean game rounds (outlier removed) | 51.34 | 51.30 | -0.04 | -1.36 to 1.31 | No |

Differences are gate_40 minus gate_30; pp = percentage points.

Day-7 retention is the primary metric because it shows whether players keep coming back after the first days, when more of them have had time to reach the gate.

## Method

1. **Data checks (SQL with DuckDB):** 90,189 players, no duplicate IDs, one extreme outlier (49,854 rounds)
2. **Group sizes:** chi-square test for sample ratio mismatch (SRM)
3. **Retention:** two-proportion z-test and 95% confidence interval
4. **Game rounds:** bootstrap confidence interval, because the data is highly skewed
5. **Sample size:** about 23,700 players per group are needed to detect a 1 pp change with 80% power; each group has about 45,000

The full analysis is in [analysis.ipynb](analysis.ipynb).

## Limitations

- **Group sizes:** the split did not trigger our SRM threshold (p = 0.009 vs. 0.001), but it is somewhat suspicious.
- **Dilution:** half of the players played about 17 rounds or fewer, so many probably never reached either gate.
- **Missing data:** there is no revenue data, so we cannot tell how the change affects income.

## Data

The data file is not included in this repository. Download `cookie_cats.csv` from [robguilarr/ab_testing_cookie_cats](https://github.com/robguilarr/ab_testing_cookie_cats) and put it in `data/`.

| Column | Meaning |
|---|---|
| `userid` | Player ID |
| `version` | `gate_30` (control) or `gate_40` (treatment) |
| `sum_gamerounds` | Rounds played in the first 14 days after installing |
| `retention_1` | Came back 1 day after installing |
| `retention_7` | Came back 7 days after installing |

## How to run

```
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

## References

- Data: [robguilarr/ab_testing_cookie_cats](https://github.com/robguilarr/ab_testing_cookie_cats)
- [Cookie Cats A/B test analysis by yikisu](https://yikisu.github.io/abtesting_cookiecats)
- [A/B Testing Mobile Games by archie-cm](https://github.com/archie-cm/A-B-Testing-Mobile-Games)
