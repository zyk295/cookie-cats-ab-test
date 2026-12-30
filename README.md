# Cookie Cats A/B test

**Keep the first gate at level 30.** Among 90,189 players, 18.20% of those assigned to Gate 40 returned on day 7, compared with 19.02% for Gate 30. The difference was **−0.82 percentage points** (95% CI −1.33 to −0.31). There was no clear improvement in average game rounds to offset this decline.

[Read the analysis](analysis.ipynb) · [Review the SQL](sql/) · [Inspect the bootstrap](src/bootstrap.py)

## Interactive Dashboard

Explore the experiment results in Tableau, switch between Day 1 and Day 7 retention, and examine treatment effects with 95% confidence intervals.

[**View Interactive Dashboard on Tableau Public →**](https://public.tableau.com/app/profile/.17952337/viz/1_17985211434230/1#1)

[![Cookie Cats A/B Test Dashboard](figures/tableau_dashboard.png)](https://public.tableau.com/app/profile/.17952337/viz/1_17985211434230/1#1)

## Would moving the gate improve retention?

The analysis compares players by their recorded assignment. Day 7 is the primary outcome for this retrospective analysis. The original experiment plan is unavailable. Retention measures return on the specified day. All differences use **Gate 40 minus Gate 30**.

| Outcome | Gate 30 (44,700) | Gate 40 (45,489) | Difference | 95% CI | Two-sided p |
|---|---:|---:|---:|---:|---:|
| Day 7 | 19.02% | 18.20% | −0.82 pp | [−1.33, −0.31] pp | 0.00155 |
| Day 1 | 44.82% | 44.23% | −0.59 pp | [−1.24, +0.06] pp | 0.07441 |

![Retention differences with 95% confidence intervals. The day 7 interval lies entirely below zero.](figures/retention_difference.png)

If the day 7 difference is causal and carries over to future cohorts, it corresponds to about **8,200 fewer returning players per million installs**. Scaling the confidence interval gives roughly 3,100 to 13,300 fewer. The data contain no revenue information.

**Allocation remains uncertain.** The split was 49.56% / 50.44%. Under an assumed 50/50 allocation, the sample ratio mismatch test gave p = 0.00861. This clears the project's 0.001 alert threshold but would trigger an alert at 0.05. Verify the planned split, assignment logs and missing events before treating the estimate as causal.

## How much does one player matter?

One Gate 30 player recorded 49,854 rounds in 14 days. Excluding this player reduced the magnitude of the estimated mean gap by **96%**. The full sample remains the primary engagement analysis because the dataset cannot establish whether this record is an error.

| Rounds per player | Gate 30 mean | Gate 40 mean | Difference | Bootstrap 95% CI |
|---|---:|---:|---:|---:|
| Full sample | 52.456 | 51.299 | −1.157 | [−4.065, +0.962] |
| Exclude the single maximum | 51.342 | 51.299 | −0.043 | [−1.365, +1.307] |
| Cap at the pooled 99th percentile | 49.136 | 48.854 | −0.282 | [−1.385, +0.767] |

Each interval uses 2,000 within-group bootstrap resamples with seed 42. The cap of 493 rounds affected 898 players and was held fixed during resampling. All three intervals include zero.

## Where do the distributions differ?

At 22 rounds, 57.91% of Gate 40 players and 56.88% of Gate 30 players had played that many rounds or fewer. This was the largest cumulative gap, about **1.03 pp**. The dataset counts rounds played and does not identify which level a player reached.

![Cumulative distribution of rounds played with a close-up of the largest separation at 22 rounds.](figures/ecdf_comparison.png)

The rank comparison was close to even (Mann–Whitney U, p = 0.05021). The two-sample K–S test detected a small distributional difference (D = 0.01027, p = 0.0115). The analysis used 9,999 label permutations to account for discrete counts and ties. These secondary tests are exploratory and their p-values are unadjusted.

## Reproduce the analysis

1. Use Python 3.10 and a virtual environment. Run the commands from the repository root.
2. Get `cookie_cats.csv` from the [data source](https://github.com/robguilarr/ab_testing_cookie_cats). Create a local `data` directory and place the file at `data/cookie_cats.csv`. The CSV is excluded from version control.
3. Install the dependencies, run the small synthetic tests, then open the notebook and run all cells in order.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m notebook analysis.ipynb
```

The notebook loads the DuckDB queries from `sql/`, imports the resampling function from `src/`, and regenerates the two PNGs in `figures/`. The first data checks should show 90,189 unique players. The experiment planning section uses illustrative traffic assumptions.

## Background and references

This is a guided practice project using public data. The [walkthrough by yikisu](https://yikisu.github.io/abtesting_cookiecats/) and [A/B Testing Mobile Games by archie-cm](https://github.com/archie-cm/A-B-Testing-Mobile-Games) informed the retention comparison. This analysis adds SQL validation, allocation diagnostics, a three-way sensitivity analysis, a permutation-calibrated distribution test and a retrospective experiment plan.
